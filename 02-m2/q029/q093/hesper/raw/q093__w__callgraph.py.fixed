"""PT019-Q093: static call graph of the a49v2 package (poly45, selector, lattice); lists every cycle (direct or mutual recursion).
Usage: python3 -I callgraph.py DIR"""
import ast, sys, os
D = sys.argv[1]; defs = {}
for f in ('poly45.py', 'selector.py', 'lattice.py'):
    t = ast.parse(open(os.path.join(D, f), encoding='utf-8').read())
    for fn in [n for n in ast.walk(t) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))]:
        calls = set()
        for c in ast.walk(fn):
            if isinstance(c, ast.Call):
                if isinstance(c.func, ast.Name): calls.add(c.func.id)
                elif isinstance(c.func, ast.Attribute): calls.add(c.func.attr)
        defs.setdefault(fn.name, set()).update(calls)
G = {k: {c for c in v if c in defs} for k, v in defs.items()}
cycles = set()
def dfs(start, node, path):
    for nx in G[node]:
        if nx == start: cycles.add(tuple(path))
        elif nx not in path and nx > start: dfs(start, nx, path + [nx])
for s in G: dfs(s, s, [s])
print('CALLGRAPH %s: %d functions; cycles: %s' % (D, len(G), sorted(cycles)))
