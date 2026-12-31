"""PT019-Q119 (Hesper) static119.py -- static call graph of the C45 reader modules (read-only AST pass over the pinned files).
Resolves: local defs, `import m [as a]`, `from m import f`, module-level aliases `x = m.f`, nested defs (a call to a nested name
is an edge to it). Builtins / stdlib / methods on values are not edges. Prints JSON: functions, edges, static reachability
from t7.read and from the module bodies (load time). usage: python3 static119.py OUT.json"""
import ast, os, sys, json, hashlib
ROOT = '/workspace/work/pt019/q109/run/ext/c45/reader'
MODS = ['t7', 'q41_layers', 'q4', 'rank3', 'selector', 'selector7', 'sub', 'pairs']
funcs = {}; edges = {}; env = {}
for m in MODS:
    src = open(os.path.join(ROOT, m + '.py'), 'rb').read(); tree = ast.parse(src)
    e = {}
    for nd in tree.body:
        if isinstance(nd, ast.Import):
            for a in nd.names:
                if a.name in MODS: e[a.asname or a.name] = ('mod', a.name)
        elif isinstance(nd, ast.ImportFrom) and nd.module in MODS:
            for a in nd.names: e[a.asname or a.name] = ('fn', nd.module, a.name)
    for nd in tree.body:      # aliases x = mod.f
        if isinstance(nd, ast.Assign) and isinstance(nd.value, ast.Attribute) and isinstance(nd.value.value, ast.Name):
            b = e.get(nd.value.value.id)
            if b and b[0] == 'mod':
                for t in nd.targets:
                    if isinstance(t, ast.Name): e[t.id] = ('fn', b[1], nd.value.attr)
    env[m] = (e, tree, hashlib.sha256(src).hexdigest())
def defs(m):
    out = {}
    def walk(node, prefix):
        for ch in ast.iter_child_nodes(node):
            if isinstance(ch, (ast.FunctionDef, ast.ClassDef)):
                q = prefix + ch.name; out[q] = ch; walk(ch, q + '.')
            else: walk(ch, prefix)
    walk(env[m][1], ''); return out
D = {m: defs(m) for m in MODS}
def resolve(m, scope, node):
    e = env[m][0]
    if isinstance(node, ast.Name):
        n = node.id
        parts = scope.split('.') if scope else []
        for k in range(len(parts), -1, -1):          # nested first, then module level
            q = '.'.join(parts[:k] + [n])
            if q in D[m]: return (m, q)
        b = e.get(n)
        if b and b[0] == 'fn': return (b[1], b[2])
    if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
        b = e.get(node.value.id)
        if b and b[0] == 'mod' and node.attr in D[b[1]]: return (b[1], node.attr)
    return None
for m in MODS:
    for q, nd in D[m].items():
        funcs['%s.%s' % (m, q)] = dict(module=m, name=q, line=nd.lineno, kind=type(nd).__name__)
        es = set()
        for sub in ast.walk(nd):
            tgt = None
            if isinstance(sub, ast.Call): tgt = resolve(m, q, sub.func)
            if tgt and tgt[1] in D[tgt[0]]: es.add('%s.%s' % tgt)
            # function objects passed as values (e.g. key=error_squared, (strict if .. else closed)(t, v))
            if isinstance(sub, (ast.Name, ast.Attribute)) and isinstance(sub.ctx, ast.Load):
                t2 = resolve(m, q, sub)
                if t2 and t2[1] in D[t2[0]] and '%s.%s' % t2 != '%s.%s' % (m, q): es.add('%s.%s' % t2)
        edges['%s.%s' % (m, q)] = sorted(es)
    # module body (load time)
    es = set()
    for nd in env[m][1].body:
        if isinstance(nd, (ast.FunctionDef, ast.ClassDef)):
            for dec in nd.decorator_list:
                for sub in ast.walk(dec):
                    if isinstance(sub, ast.Call):
                        t = resolve(m, '', sub.func)
                        if t: es.add('%s.%s' % t)
            continue
        if (isinstance(nd, ast.If) and isinstance(nd.test, ast.Compare) and isinstance(nd.test.left, ast.Name)
                and nd.test.left.id == '__name__'): continue          # __main__ block: not run on import
        for sub in ast.walk(nd):
            if isinstance(sub, ast.Call):
                t = resolve(m, '', sub.func)
                if t and t[1] in D[t[0]]: es.add('%s.%s' % t)
    edges['%s.<module>' % m] = sorted(es)
def reach(start):
    seen = set(); st = list(start)
    while st:
        x = st.pop()
        if x in seen: continue
        seen.add(x); st += edges.get(x, [])
    return seen
R_read = reach(['t7.read']); R_load = reach(['%s.<module>' % m for m in MODS])
# classes: a ClassDef reached means its dataclass __init__ is generated (Result / Selection); methods none
json.dump(dict(sha={m: env[m][2] for m in MODS}, functions=funcs, edges=edges, reach_read=sorted(R_read), reach_load=sorted(R_load)),
          open(sys.argv[1], 'w'), indent=1)
print('functions', len(funcs), 'static-reachable from t7.read', len(R_read), 'load-time', len(R_load))
print('unreachable from both:', sorted(set(funcs) - R_read - R_load))
