"""PT019-Q126 (Hesper) static126.py -- static check that no C45 read-time call remains on the cl7chain_v2 path (read-only AST pass).
For every module the chain imports (cl7chain_v2/*.py + the frozen Q058 modules it loads), list: call sites of c45_fallback / c45_read /
witness_scan_reference / witness, references to the names c45 / t7 / CL.c45, and which d4 module each witness call resolves to.
usage: python3 -I static126.py OUT.json"""
import ast, os, sys, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); V2 = os.path.join(HERE, 'cl7chain_v2'); FZ = '/workspace/work/pt019/q029/q099/frozen/q058'
FILES = [os.path.join(V2, f) for f in sorted(os.listdir(V2)) if f.endswith('.py')] + \
        [os.path.join(FZ, m + '.py') for m in ('g7', 'umn', 'chain6', 'zrd4', 'g1', 'm2_first', 'd4', 'tfn_sr') if os.path.exists(os.path.join(FZ, m + '.py'))]
WATCH = {'c45_fallback', 'c45_read', 'witness_scan_reference', 'witness', 'read'}
res = {}
for p in FILES:
    src = open(p, 'rb').read(); tree = ast.parse(src); rows = []
    for nd in ast.walk(tree):
        if isinstance(nd, ast.Call):
            f = nd.func; name = f.attr if isinstance(f, ast.Attribute) else (f.id if isinstance(f, ast.Name) else None)
            base = ast.unparse(f.value) if isinstance(f, ast.Attribute) else ''
            if name in WATCH and not (name == 'read' and base not in ('t7', 'T7', 'CL.c45')):
                rows.append(dict(line=nd.lineno, call=ast.unparse(f)))
        if isinstance(nd, ast.Attribute) and nd.attr in ('c45', 'c45_read', 'c45_fallback'):
            rows.append(dict(line=nd.lineno, ref=ast.unparse(nd)))
    defs = [n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name in WATCH]
    imps = sorted({a.name for n in ast.walk(tree) if isinstance(n, (ast.Import, ast.ImportFrom)) for a in n.names} |
                  {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module})
    res[os.path.relpath(p, '/workspace/work/pt019')] = dict(sha256=hashlib.sha256(src).hexdigest(), defs=defs, sites=rows, imports=imps)
json.dump(res, open(sys.argv[1], 'w'), indent=1)
for k, v in res.items():
    print(k, v['sha256'][:8], 'defs', v['defs'], 'sites', [(r['line'], r.get('call') or r.get('ref')) for r in v['sites']])
