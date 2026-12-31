"""PT019-Q150 (Hesper, A03) static150.py -- static (AST) call graph, stdlib only, on the PINNED current chains:
  CL6 = q137 chain6_v7.py (2a784d77...) ; CL7 = q132 run132.py + cl7chain_v4/*.py ; loader = cl7load v3.1 (7272416b...) ;
  C45 = the eight reader modules (ext/c45/reader, SHA = cl7load MANIFEST).  Question (Q148-A00 sec b): is
  c45:pairs.int_kernel (pairs.py L18) reachable from the live entry points, and is pairs loaded?
Resolution: module-level defs, class methods, nested defs; Name -> local def / 'from m import f'; Attribute on a module
alias -> m.f; any Attribute whose attr is a CL7 method (a49_select, f5_centre, c45_read, recheck) -> loader node
CL7.<attr>; loader CL7.c45_read -> c45:t7.read (L380 self.c45.read, self.c45 = C.entry = t7); CL7.__init__ -> every C45
module body (Package('c45') executes them; load phase).  Entry files are run as __main__, so their main block counts.
Frozen q052/q058 modules (m2_first, zrd4, chain6, umn, g7, g1, ...) are outside the C45 tree and never import it (checked:
no 'c45'/'pairs' token in them); they are treated as leaves.  Output: logs/static150.json + text summary on stdout."""
import ast, os, sys, json, hashlib, collections
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
Q132 = '/tmp/pt019a/02-m2/q029/q132'; R137 = '/workspace/work/pt019/q137/run'; R109 = '/workspace/work/pt019/q109/run'
C45 = os.path.join(R109, 'ext', 'c45', 'reader')
MODS = {'cl6:chain6_v7': os.path.join(R137, 'chain6_v7.py'), 'cl7:run132': os.path.join(Q132, 'run132.py')}
for f in sorted(os.listdir(os.path.join(Q132, 'cl7chain_v4'))):
    if f.endswith('.py'): MODS['cl7:' + f[:-3]] = os.path.join(Q132, 'cl7chain_v4', f)
MODS['ld:cl7load'] = os.path.join(R109, 'cl7', 'cl7load.py')
for f in sorted(os.listdir(C45)):
    if f.endswith('.py'): MODS['c45:' + f[:-3]] = os.path.join(C45, f)
ENTRY = {'cl6:chain6_v7', 'cl7:run132'}
CLMETH = {'a49_select', 'f5_centre', 'c45_read', 'recheck'}
FROZ = ['/workspace/work/pt019/q137/run/frozen/q052', '/workspace/work/pt019/q029/q099/frozen/q058']
frozen_hits = []
for d in FROZ:
    for root, _, fs in os.walk(d):
        for f in fs:
            if f.endswith('.py') and ('c45' in open(os.path.join(root, f)).read() or 'import pairs' in open(os.path.join(root, f)).read()):
                frozen_hits.append(os.path.join(root, f))
def pkg(m): return m.split(':')[0]
def resolve(mod, name):
    p = pkg(mod); cand = (p if p != 'ld' else 'ld') + ':' + name
    if p in ('cl7',) and cand not in MODS: return None
    return cand if cand in MODS else None
nodes = {}; edges = collections.defaultdict(set); lines = {}
for mod, path in MODS.items():
    tree = ast.parse(open(path).read(), path)
    alias = {}; fromimp = {}
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for a in n.names:
                r = resolve(mod, a.name)
                if r: alias[a.asname or a.name] = r
        elif isinstance(n, ast.ImportFrom) and n.module:
            r = resolve(mod, n.module)
            if r:
                for a in n.names: fromimp[a.asname or a.name] = r + '.' + a.name
    defs = {}
    def collect(body, prefix):
        for s in body:
            if isinstance(s, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                q = prefix + s.name; defs[q] = s; collect(s.body, q + '.')
    collect(tree.body, '')
    top = {q.split('.')[0] for q in defs}
    def refs(owner, node, qual):
        stack = list(ast.iter_child_nodes(node)) if not isinstance(node, list) else list(node)
        while stack:
            n = stack.pop()
            if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                edges[owner].add(mod + '.' + qual + n.name if qual else mod + '.' + n.name); continue
            if isinstance(n, ast.Name):
                if qual and (qual + n.id) in defs: edges[owner].add(mod + '.' + qual + n.id)
                elif n.id in top: edges[owner].add(mod + '.' + n.id)
                elif n.id in fromimp: edges[owner].add(fromimp[n.id])
            elif isinstance(n, ast.Attribute):
                if isinstance(n.value, ast.Name) and n.value.id in alias: edges[owner].add(alias[n.value.id] + '.' + n.attr)
                if n.attr in CLMETH and pkg(mod) != 'c45': edges[owner].add('ld:cl7load.CL7.' + n.attr)
                if isinstance(n.value, ast.Name) and n.value.id == 'self' and mod == 'ld:cl7load':
                    pass
            stack.extend(ast.iter_child_nodes(n))
    body = [s for s in tree.body if not isinstance(s, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))]
    if mod not in ENTRY:   # drop "if __name__ == '__main__'" blocks of non-entry modules
        body = [s for s in body if not (isinstance(s, ast.If) and 'main' in ast.unparse(s.test))]
    nodes[mod + '.<module>'] = path; refs(mod + '.<module>', body, '')
    for q, d in defs.items():
        nodes[mod + '.' + q] = path; lines[mod + '.' + q] = d.lineno
        inner = d.body if not isinstance(d, ast.ClassDef) else [s for s in d.body if not isinstance(s, (ast.FunctionDef, ast.ClassDef))]
        refs(mod + '.' + q, inner, q + '.')
        if isinstance(d, ast.ClassDef):
            for s in d.body:
                if isinstance(s, (ast.FunctionDef, ast.ClassDef)): edges[mod + '.' + q].add(mod + '.' + q + '.' + s.name)
# loader boundary (cl7load L345-387, read in the pinned file)
edges['ld:cl7load.CL7.c45_read'].add('c45:t7.read')
edges['ld:cl7load.CL7.a49_select'].add('A49:selector.select'); edges['ld:cl7load.CL7.f5_centre'].add('F5INT:f5int.F5int')
LOADPHASE = sorted(m + '.<module>' for m in MODS if pkg(m) == 'c45')
for m in LOADPHASE: edges['ld:cl7load.CL7.__init__'].add(m)
def closure(starts):
    seen = set(); st = list(starts)
    while st:
        x = st.pop()
        if x in seen: continue
        seen.add(x); st.extend(edges.get(x, ()))
    return seen
TARGET = 'c45:pairs.int_kernel'
assert TARGET in nodes and lines[TARGET] == 18, lines.get(TARGET)
# CL7.__init__ is reached by construction (cl7bind L44 / chain6_v7 L114: CL = cl7load.CL7(...)) -> model as entry edge
res = {}
for chain, entry in (('CL6', 'cl6:chain6_v7.<module>'), ('CL7', 'cl7:run132.<module>')):
    full = closure([entry, 'ld:cl7load.CL7.__init__'])
    run = closure([entry]) - {'ld:cl7load.CL7.__init__'}
    runc45 = sorted(x for x in run if x.startswith('c45:'))
    boundary = sorted(x for x in run if x.startswith('ld:cl7load.CL7.'))
    res[chain] = dict(entry=entry, reach_total=len(full), c45_load_bodies=LOADPHASE, c45_runtime_reachable=runc45,
                      loader_methods_reached=boundary, target_runtime_reachable=TARGET in run,
                      pairs_module_loaded=('c45:pairs.<module>' in full))
rev = collections.defaultdict(set)
for a, bs in edges.items():
    for b in bs: rev[b].add(a)
def callers_chain(t):
    seen = set(); st = [t]
    while st:
        x = st.pop()
        for c in rev.get(x, ()):
            if c not in seen: seen.add(c); st.append(c)
    return sorted(seen)
t7reach = sorted(x for x in closure(['c45:t7.read']) if x.startswith('c45:'))
loadreach = sorted(x for x in closure(LOADPHASE) if x.startswith('c45:'))
out = dict(pins={m: sha(p) for m, p in MODS.items()}, frozen_trees_mentioning_c45=frozen_hits,
           target=TARGET, target_line=lines[TARGET], direct_callers=sorted(rev[TARGET]), all_transitive_callers=callers_chain(TARGET),
           t7_read_closure_c45=t7reach, target_in_t7_read_closure=TARGET in t7reach,
           c45_module_body_closure=loadreach, target_in_load_closure=TARGET in loadreach, chains=res)
os.makedirs(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logs'), exist_ok=True)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logs', 'static150.json'), 'w'), indent=1)
print('target', TARGET, 'L%d' % lines[TARGET])
print('direct callers:', out['direct_callers'])
print('transitive callers:', out['all_transitive_callers'])
print('t7.read closure: %d C45 defs; target inside: %s' % (len(t7reach), out['target_in_t7_read_closure']))
print('C45 module-body closure:', loadreach, '; target inside:', out['target_in_load_closure'])
print('frozen q052/q058 files mentioning c45/import pairs:', frozen_hits)
for c, r in res.items():
    print('%s: loader methods reached at run time %s | C45 defs reachable at run time %d %s | pairs loaded %s | target reachable %s' % (
        c, r['loader_methods_reached'], len(r['c45_runtime_reachable']), r['c45_runtime_reachable'][:6], r['pairs_module_loaded'], r['target_runtime_reachable']))
