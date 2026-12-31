"""PT019-Q078-A03 dependency audit of the frozen modules (Hesper). TEST ONLY; reads source text with ast, executes nothing.
For every frozen module of A49 (selector, lattice, poly45), C45 reader (t7, q41_layers, q4, rank3, selector, selector7, sub,
pairs) and F5-INT (f5int):
  * every import statement (line, scope, module, names),
  * every use of the names sys / os / io / builtins / importlib / __import__ / open / Path / __file__ (line, scope, text),
  * every builtin name referenced, every '_'-prefixed attribute, every frame/introspection attribute,
  * scope = top | def:<f> | main-block (under `if __name__ == '__main__'`) | cli-def:<f> (a top-level def named main whose
    name is referenced only inside the main-block: A49 selector.main; every other def counts as business); 'business' = top or def (not main-block / cli-def).
Derives, per package, the capability set the loader v3 must grant (stdlib module -> attributes; builtins) and compares it
with cl7load v3 MANIFEST[...]['caps'] (must be equal).
usage: python3 -I -B audit.py OUT.tsv CAPS.json"""
import ast, builtins, hashlib, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cl7load as L

WATCH = {'sys', 'os', 'io', 'builtins', 'importlib', '__import__', 'open', 'Path', '__file__', '__builtins__'}
INTROSPECT = L.INTROSPECT_ATTRS
BUILTIN_NAMES = set(dir(builtins))
# Builtins needed by code that the stdlib GENERATES and execs in the package module's globals (not visible in the source):
# dataclasses (3.12) compiles __eq__ etc. with the class module's globals; __eq__ returns NotImplemented for a foreign class.
# Found in Q078 by the v3 loader itself (CL7Gap "builtin 'NotImplemented' not granted" on Selection == Selection of another
# namespace), see reg/AUDIT.out.
IMPLICIT = {('dataclasses', 'dataclass'): ('NotImplemented',)}


def is_main_test(node):
    t = node.test
    return (isinstance(t, ast.Compare) and isinstance(t.left, ast.Name) and t.left.id == '__name__'
            and len(t.comparators) == 1 and isinstance(t.comparators[0], ast.Constant) and t.comparators[0].value == '__main__')


def audit(key, name, path):
    src = open(path, 'rb').read(); tree = ast.parse(src, path); lines = src.decode().splitlines()
    scope = {}                                  # id(node) -> scope label

    def walk(node, label):
        for ch in ast.iter_child_nodes(node):
            lab = label
            if isinstance(node, ast.Module) and isinstance(ch, ast.If) and is_main_test(ch):
                lab = 'main-block'
            elif isinstance(ch, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and label == 'top':
                lab = ('def:' if not isinstance(ch, ast.ClassDef) else 'class:') + ch.name
            scope[id(ch)] = lab
            walk(ch, lab)
    scope[id(tree)] = 'top'; walk(tree, 'top')
    # cli-only top-level defs: name loaded only inside main-block
    tops = {n.name for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
    refs = {}
    for n in ast.walk(tree):
        if isinstance(n, ast.Name) and n.id in tops:
            refs.setdefault(n.id, set()).add(scope[id(n)])
    cli = {f for f in tops if f == 'main' and refs.get(f) and all(s == 'main-block' for s in refs[f])}   # conservative: only a def main() called solely from the __main__ block counts as CLI-only; every other def is business (it may be called by other modules or the harness)

    def sc(n):
        s = scope[id(n)]
        if s.split(':', 1)[-1] in cli and s.startswith('def:'):
            return 'cli-' + s
        return s

    def biz(n): return sc(n) in ('top',) or sc(n).startswith(('def:', 'class:'))
    rows = []; caps_mod = {}; caps_bi = set(); flags = []
    alias = {}                                   # local name -> stdlib module (for `import X [as Y]`)
    pkgmods = set(L.MANIFEST[key]['modules'])
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for a in n.names:
                rows.append((key, name, n.lineno, 'import', 'import ' + a.name + (' as ' + a.asname if a.asname else ''), sc(n), 'Y' if biz(n) else 'N', lines[n.lineno - 1].strip()))
                top = a.name.split('.')[0]
                if top not in pkgmods:
                    alias[a.asname or top] = top
                    if biz(n): caps_mod.setdefault(top, set())
        elif isinstance(n, ast.ImportFrom):
            nm = ', '.join(a.name for a in n.names)
            rows.append((key, name, n.lineno, 'import', 'from %s import %s' % (n.module, nm), sc(n), 'Y' if biz(n) else 'N', lines[n.lineno - 1].strip()))
            if n.module.split('.')[0] not in pkgmods and biz(n):
                caps_mod.setdefault(n.module, set()).update(a.name for a in n.names)
                for a in n.names:
                    caps_bi.update(IMPLICIT.get((n.module, a.name), ()))
    attrval = {id(n.value) for n in ast.walk(tree) if isinstance(n, ast.Attribute)}
    for n in ast.walk(tree):
        if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and n.value.id in alias:
            m = alias[n.value.id]
            if biz(n): caps_mod.setdefault(m, set()).add(n.attr)
            if m in ('sys', 'os', 'io', 'builtins', 'importlib', 'argparse', 'json', 'random'):
                rows.append((key, name, n.lineno, 'use', '%s.%s' % (n.value.id, n.attr), sc(n), 'Y' if biz(n) else 'N', lines[n.lineno - 1].strip()))
        elif isinstance(n, ast.Name) and n.id in WATCH and not (id(n) in attrval and n.id in alias):
            rows.append((key, name, n.lineno, 'name', n.id, sc(n), 'Y' if biz(n) else 'N', lines[n.lineno - 1].strip()))
        if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load) and n.id in BUILTIN_NAMES and biz(n):
            caps_bi.add(n.id)
        if isinstance(n, ast.Attribute) and (n.attr.startswith('_') or n.attr in INTROSPECT):
            flags.append((key, name, n.lineno, 'attr', n.attr, sc(n), 'Y' if biz(n) else 'N', lines[n.lineno - 1].strip()))
        if isinstance(n, ast.Name) and n.id.startswith('__') and n.id not in ('__name__', '__file__', '__doc__'):
            flags.append((key, name, n.lineno, 'dunder-name', n.id, sc(n), 'Y' if biz(n) else 'N', lines[n.lineno - 1].strip()))
    return rows, flags, caps_mod, caps_bi, hashlib.sha256(src).hexdigest(), cli


def main():
    out, capsf = sys.argv[1], sys.argv[2]
    allrows, allflags, derived, shas = [], [], {}, {}
    for key, m in L.MANIFEST.items():
        cm, cb = {}, set()
        for name in m['modules']:
            p = os.path.join(m['root'], name + '.py')
            rows, flags, cmod, cbi, h, cli = audit(key, name, p)
            assert h == m['modules'][name], ('frozen SHA', p)
            shas['%s/%s' % (key, name)] = h
            allrows += sorted(set(rows), key=lambda r: (r[2], r[4])); allflags += flags
            for k2, v in cmod.items(): cm.setdefault(k2, set()).update(v)
            cb |= cbi
            if cli: allrows.append((key, name, 0, 'cli-only-def', ','.join(sorted(cli)), 'top', 'N', 'referenced only under __main__'))
        cm.pop('pathlib', None)                     # served by the PinnedPath shim, not by a stdlib proxy
        derived[key] = dict(stdlib={k2: sorted(v) for k2, v in sorted(cm.items())},
                            builtins=sorted(cb - L.DENY_BUILTINS), denied_builtins_used=sorted(cb & L.DENY_BUILTINS))
    with open(out, 'w') as f:
        f.write('pkg\tmodule\tline\tkind\twhat\tscope\tbusiness\tsource\n')
        for r in allrows + allflags: f.write('\t'.join(map(str, r)) + '\n')
    json.dump(derived, open(capsf, 'w'), indent=1, sort_keys=True)
    ok = True
    for key, d in derived.items():
        man = L.MANIFEST[key]['caps']
        same = ({k: sorted(v) for k, v in man['stdlib'].items()} == d['stdlib'] and sorted(man['builtins']) == d['builtins'])
        ok &= same and not d['denied_builtins_used']
        print('%s: derived stdlib caps %s' % (key, d['stdlib']))
        print('%s: derived builtins (%d) %s; denied builtins used in business code: %s; == cl7load v3 MANIFEST caps: %s'
              % (key, len(d['builtins']), ' '.join(d['builtins']), d['denied_builtins_used'] or 'none', 'YES' if same else 'NO'))
    biz_sys = [r for r in allrows if r[4].split('.')[0].replace('import ', '') in ('sys', 'os', 'io', 'builtins', 'importlib') and r[6] == 'Y' and r[3] != 'import']
    biz_flags = [r for r in allflags if r[6] == 'Y']
    print('business uses of sys/os/io/builtins/importlib attributes: %d %s' % (len(biz_sys), biz_sys))
    print("business '_'-attributes / introspection attributes / dunder names: %d %s" % (len(biz_flags), biz_flags))
    print('frozen module SHA-256 all match manifest (%d modules); rows %d; flags %d; caps == manifest: %s; RESULT TEST'
          % (len(shas), len(allrows), len(allflags), 'YES' if ok else 'NO'))
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
