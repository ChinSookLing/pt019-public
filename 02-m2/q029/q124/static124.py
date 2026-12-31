"""PT019-Q124 (Hesper) static124.py -- static call graph of the frozen ZR/kernel modules on the CL6 and CL7 chains
(read-only AST pass; nothing imported or run). Scope = every .py the chain imports from the frozen dirs (and their src/),
plus the F5-INT module f5int.py. Node id = 'q052:zrd4.lagrange' (CL6 tree) / 'q058:g7.int_kernel' (CL7 tree) / 'f5:f5int.v5'.
Resolves: local defs (nested first), `import m [as a]`, `from m import f [as a]`, module-level aliases `X = Y.attr`
(attr a function or a module alias of Y), tuple aliases `a, b = Y.f, Y.g`, attribute chains `M.SR.fold`, and functions
passed as values. `if __name__ == '__main__'` blocks of frozen modules are NOT load-time. Entry points = every scope
function referenced (call or value) anywhere in the harness files of that chain, plus cl7load L386 self.f5.F5int.
usage: python3 static124.py OUT.json"""
import ast, os, sys, json, hashlib
F52 = '/workspace/work/pt019/q109/run/frozen/q052'; F58 = '/workspace/work/pt019/q029/q099/frozen/q058'
F5 = '/workspace/work/pt019/q109/run/ext/f5int/PT008-TFN-F5-INT-v1.0/F5INT/f5int.py'
CC = '/tmp/pt019a/02-m2/q029/q111/cl7chain'
LANES = {'cl6': dict(tag='q052', dir=F52, harness=['/workspace/work/pt019/q109/chain6_v6.py']),
         'cl7': dict(tag='q058', dir=F58, harness=[CC + '/g2cl7.py', CC + '/threefcl7.py', CC + '/d4cl7.py', CC + '/cl7bind.py'])}
MODS = {}          # modid -> dict(path, tree, env, defs, sha)
def modfile(d, name):
    for p in (os.path.join(d, name + '.py'), os.path.join(d, 'src', name + '.py')):
        if os.path.exists(p): return p
def load(modid, path, d):
    if modid in MODS: return
    src = open(path, 'rb').read(); tree = ast.parse(src)
    MODS[modid] = dict(path=path, tree=tree, env={}, defs={}, sha=hashlib.sha256(src).hexdigest(), dir=d)
    out = {}
    def walk(node, prefix):
        for ch in ast.iter_child_nodes(node):
            if isinstance(ch, (ast.FunctionDef, ast.ClassDef)):
                q = prefix + ch.name; out[q] = ch; walk(ch, q + '.')
            else: walk(ch, prefix)
    walk(tree, ''); MODS[modid]['defs'] = out
    for nd in ast.walk(tree):                      # imports anywhere (module level or inside functions)
        if isinstance(nd, ast.Import):
            for a in nd.names:
                p = modfile(d, a.name) if d else None
                if a.name == 'f5int': p = F5
                if p:
                    mid = tagof(d) + ':' + a.name if a.name != 'f5int' else 'f5:f5int'
                    load(mid, p, d if a.name != 'f5int' else None); MODS[modid]['env'][a.asname or a.name] = ('mod', mid)
        elif isinstance(nd, ast.ImportFrom) and nd.module and d and modfile(d, nd.module):
            mid = tagof(d) + ':' + nd.module; load(mid, modfile(d, nd.module), d)
            for a in nd.names: MODS[modid]['env'][a.asname or a.name] = ('fn', mid, a.name)
def tagof(d): return {F52: 'q052', F58: 'q058'}.get(d, 'h')
def rx(modid, scope, node):
    """resolve an expression to ('mod', mid) or ('fn', mid, qual) or None"""
    M = MODS[modid]
    if isinstance(node, ast.Name):
        parts = scope.split('.') if scope else []
        for k in range(len(parts), -1, -1):
            q = '.'.join(parts[:k] + [node.id])
            if q in M['defs']: return ('fn', modid, q)
        return M['env'].get(node.id)
    if isinstance(node, ast.Attribute):
        b = rx(modid, scope, node.value)
        if b and b[0] == 'mod':
            T = MODS[b[1]]
            if node.attr in T['defs']: return ('fn', b[1], node.attr)
            return T['env'].get(node.attr)
    return None
def aliases():
    for _ in range(3):                             # fixpoint over module-level aliases
        for mid, M in MODS.items():
            for nd in M['tree'].body:
                if isinstance(nd, ast.Assign):
                    tg, vl = nd.targets[0], nd.value
                    pairs = list(zip(tg.elts, vl.elts)) if isinstance(tg, ast.Tuple) and isinstance(vl, ast.Tuple) else [(tg, vl)]
                    for t, v in pairs:
                        if isinstance(t, ast.Name) and isinstance(v, ast.Attribute):
                            b = rx(mid, '', v)
                            if b: M['env'][t.id] = b
def is_main(nd):
    return (isinstance(nd, ast.If) and isinstance(nd.test, ast.Compare) and isinstance(nd.test.left, ast.Name)
            and nd.test.left.id == '__name__')
def refs(mid, scope, node):
    out = set()
    for sub in ast.walk(node):
        if isinstance(sub, (ast.Name, ast.Attribute)) and isinstance(getattr(sub, 'ctx', None), ast.Load):
            b = rx(mid, scope, sub)
            if b and b[0] == 'fn' and b[2] in MODS[b[1]]['defs']: out.add('%s.%s' % (b[1], b[2]))
    return out
res = {}
for lane, cfg in LANES.items():
    for h in cfg['harness']:
        load('h:' + os.path.basename(h)[:-3], h, cfg['dir'] if 'chain6_v6' in h else F58)
load('f5:f5int', F5, None)
aliases()
funcs, edges = {}, {}
for mid, M in MODS.items():
    for q, nd in M['defs'].items():
        nm = '%s.%s' % (mid, q); funcs[nm] = dict(module=mid, name=q, line=nd.lineno, kind=type(nd).__name__, path=M['path'])
        edges[nm] = sorted(refs(mid, q, nd) - {nm})
    body = set()
    for nd in M['tree'].body:
        if isinstance(nd, (ast.FunctionDef, ast.ClassDef)):
            for dec in nd.decorator_list: body |= refs(mid, '', dec)
            continue
        if is_main(nd) and not mid.startswith('h:'): continue
        body |= refs(mid, '', nd)
    edges[mid + '.<module>'] = sorted(body)
def reach(start):
    seen = set(); st = list(start)
    while st:
        x = st.pop()
        if x in seen: continue
        seen.add(x); st += edges.get(x, [])
    return seen
for lane, cfg in LANES.items():
    hs = ['h:' + os.path.basename(h)[:-3] for h in cfg['harness']]
    entry = set()
    for h in hs:
        for k, v in edges.items():
            if k.startswith(h + '.'): entry |= {e for e in v if not e.startswith('h:')}
    entry.add('f5:f5int.F5int')                    # cl7load v3.1 L386: self.f5.F5int(v)
    scope_mods = sorted(m for m in MODS if m.startswith(cfg['tag'] + ':') or m == 'f5:f5int')
    R = reach(entry); L = reach(['%s.<module>' % m for m in scope_mods])
    sf = sorted(f for f in funcs if funcs[f]['module'] in scope_mods)
    res[lane] = dict(scope_modules={m: dict(path=MODS[m]['path'], sha=MODS[m]['sha']) for m in scope_mods}, entry=sorted(entry),
                     functions=sf, reach_read=sorted(x for x in R if x in funcs and funcs[x]['module'] in scope_mods),
                     reach_load=sorted(x for x in L if x in funcs and funcs[x]['module'] in scope_mods))
    print(lane, 'scope modules', len(scope_mods), 'functions', len(sf), 'entry', len(entry), 'static-reachable', len(res[lane]['reach_read']),
          'load-time', len(res[lane]['reach_load']), 'unreachable', len(set(sf) - R - L))
json.dump(dict(lanes=res, functions=funcs, edges=edges), open(sys.argv[1], 'w'), indent=1)
