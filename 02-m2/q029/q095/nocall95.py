"""PT019-Q095 TEST: AST check of chain6_v4.py -- names that must no longer appear on the main path (k_C2, k_star,
k_C2_rec, lrc_time, witness, SystemExit) and the F5-INT call sites (CL.f5_centre must receive f5_adapt output only)."""
import ast, sys
t = ast.parse(open(sys.argv[1]).read()); names = {}
for n in ast.walk(t):
    k = n.id if isinstance(n, ast.Name) else n.attr if isinstance(n, ast.Attribute) else None
    if k: names[k] = names.get(k, 0) + 1
for k in ('k_C2', 'k_star', 'k_C2_rec', 'KC2', 'lrc_time', 'witness', 'SystemExit'):
    print('%-10s references %d' % (k, names.get(k, 0)))
defs = sorted(n.name for n in ast.walk(t) if isinstance(n, ast.FunctionDef))
print('k_C2 defined:', 'k_C2' in defs, '| f5_adapt defined:', 'f5_adapt' in defs, '| fail_check defined:', 'fail_check' in defs)
calls = [n for n in ast.walk(t) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == 'f5_centre']
for c in calls: print('CL.f5_centre call at line %d, argument: %s' % (c.lineno, ast.unparse(c.args[0])))
