"""PT019-Q130 (Hesper) static130.py -- AST audit of cl7chain_v2 (q126, archive) vs cl7chain_v3 (q130): every call site of
reduce12 / certify / chain_zr / dispatch7, every loop whose body calls reduce12, and the domain-check calls at each entry."""
import ast, os, json, hashlib
V2 = '/tmp/pt019a/02-m2/q029/q126/cl7chain_v2'; V3 = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cl7chain_v3')
def audit(d):
    out = {}
    for f in sorted(os.listdir(d)):
        if not f.endswith('.py'): continue
        src = open(os.path.join(d, f)).read(); t = ast.parse(src); rec = dict(sha=hashlib.sha256(src.encode()).hexdigest()[:16], calls=[], loops_calling_reduce12=[], entry_checks={})
        par = {}
        for n in ast.walk(t):
            for c in ast.iter_child_nodes(n): par[c] = n
        def fn_of(n):
            while n in par:
                n = par[n]
                if isinstance(n, ast.FunctionDef): return n.name
            return '<module>'
        for n in ast.walk(t):
            if isinstance(n, ast.Call):
                nm = n.func.attr if isinstance(n.func, ast.Attribute) else getattr(n.func, 'id', None)
                if nm in ('reduce12', 'certify', 'chain_zr', 'dispatch7'):
                    rec['calls'].append('%s L%d in %s()' % (nm, n.lineno, fn_of(n)))
            if isinstance(n, (ast.For, ast.While)):
                if any(isinstance(c, ast.Call) and (getattr(c.func, 'attr', None) == 'reduce12' or getattr(c.func, 'id', None) == 'reduce12') for c in ast.walk(n)):
                    rec['loops_calling_reduce12'].append('L%d %s' % (n.lineno, ast.unparse(n).splitlines()[0]))
            if isinstance(n, ast.FunctionDef) and n.name in ('reduce12', 'certify', 'chain_zr', 'dispatch7'):
                rec['entry_checks'][n.name] = [ast.unparse(s)[:90] for s in n.body[:6] if 'DOM.check' in ast.unparse(s)]
                if n.name == 'reduce12':
                    rec['reduce12_body_drop_lines'] = [ast.unparse(s)[:100] for s in n.body if 'drop' in ast.unparse(s) or 'four' in ast.unparse(s)][:6]
        out[f] = rec
    return out
r = dict(v2=audit(V2), v3=audit(V3))
print(json.dumps(r, indent=1, ensure_ascii=False))
v3loops = sum(len(x['loops_calling_reduce12']) for x in r['v3'].values()); v2loops = sum(len(x['loops_calling_reduce12']) for x in r['v2'].values())
print('SUMMARY loops calling reduce12: v2 %d, v3 %d' % (v2loops, v3loops))
