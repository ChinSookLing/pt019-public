"""PT019-Q089 TEST: AST listing of what chain6_v2.py takes from the Q049 modules (M = m2_first, umn) and from CL (cl7load)."""
import ast, sys
t = ast.parse(open(sys.argv[1]).read()); use = {}
for n in ast.walk(t):
    if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and n.value.id in ('M', 'umn', 'CL', 'cl7load'):
        use.setdefault(n.value.id, set()).add(n.attr)
for k in sorted(use): print(k, sorted(use[k]))
print('M.witness referenced:', 'witness' in use.get('M', set()))
