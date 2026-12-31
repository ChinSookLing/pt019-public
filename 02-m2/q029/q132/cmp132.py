"""PT019-Q132 (Hesper) cmp132.py -- TEST: plane7 v2 (Q117-A02-v2, a6fd6d2d...) vs v3 (Q129-A02, 6f9d792d...) family tables on
chain 45 / 46 families (A from logs/chain4{5,6}.r7.tsv).  Each family: fresh family_prep in both modules (caches cleared), table
equality (==) and SHA-256 of repr.  v2 only where its time is expected < 120 s; v2 is run in a child process with a hard 120 s
timeout, so a family whose v2 time exceeds 120 s is reported as v2_timeout (not compared).
usage: python3 -I cmp132.py FAMLIST.tsv OUT.tsv      FAMLIST: chain<TAB>A<TAB>v2_expected_s (or '-')"""
import sys, os, ast, time, hashlib, importlib.util, subprocess, json
sys.dont_write_bytecode = True
V2 = '/tmp/pt019a/02-m2/q029/q130/cl7chain_v3/plane7.py'; V3 = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cl7chain_v4', 'plane7.py')
SHA = {V2: 'a6fd6d2dddb3daee0ac340c115de846007df374fc630e3ec3712ac118b924bcb', V3: '6f9d792d68e634c9c48a4bc64dbd31316f45a1d3fef5342e4cbe4b6011034c1c'}
def load(p, name):
    assert hashlib.sha256(open(p, 'rb').read()).hexdigest() == SHA[p]
    sp = importlib.util.spec_from_file_location(name, p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
if sys.argv[1] == 'child':                       # child: python3 -I cmp132.py child v2|v3 A TMP -> repr to TMP, prints json {sha, n, s}
    m = load(V2 if sys.argv[2] == 'v2' else V3, 'p7' + sys.argv[2]); A = ast.literal_eval(sys.argv[3])
    t = time.perf_counter(); tab = m.family_prep(A); s = time.perf_counter() - t
    r = repr(tab); open(sys.argv[4], 'w').write(r)
    print(json.dumps(dict(sha=hashlib.sha256(r.encode()).hexdigest(), n=len(tab), s=s, len=len(r)))); sys.exit(0)
rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[1]) if l.strip() and not l.startswith('chain\t')]
out = open(sys.argv[2], 'w'); out.write('chain\tA\tS\tv2_expected_s\tv2_s\tv3_s\tN6\tv2_sha\tv3_sha\tequal\n')
v3m = load(V3, 'p7v3_in')
for ch, As, exp in rows:
    A = ast.literal_eval(As); S = sum(abs(a) + abs(b) for a, b in A)
    t = time.perf_counter(); t3 = v3m.family_prep(A); s3 = time.perf_counter() - t; v3m._CACHE.clear()
    h3 = hashlib.sha256(repr(t3).encode()).hexdigest()
    if exp != '-' and float(exp) >= 120:
        out.write('%s\t%s\t%d\t%s\tskipped(v2>=120s)\t%.3f\t%d\t-\t%s\t-\n' % (ch, As, S, exp, s3, len(t3), h3)); out.flush(); continue
    try:
        tmp = '/tmp/cmp132_v2.repr'
        p = subprocess.run([sys.executable, '-I', __file__, 'child', 'v2', As, tmp], capture_output=True, text=True, timeout=120)
        j = json.loads(p.stdout); r2 = open(tmp).read(); os.remove(tmp)
        # exact comparison: the full v2 repr string == the full v3 repr string (labels, every Fraction vertex, order), and the
        # v2 table rebuilt from that repr == the v3 table as values
        eq = (r2 == repr(t3)) and (j['sha'] == h3) and (eval(r2, {'Fraction': v3m.F}) == t3)
        out.write('%s\t%s\t%d\t%s\t%.3f\t%.3f\t%d\t%s\t%s\t%s\n' % (ch, As, S, exp, j['s'], s3, len(t3), j['sha'], h3, eq))
    except subprocess.TimeoutExpired:
        out.write('%s\t%s\t%d\t%s\tv2_timeout(120s)\t%.3f\t%d\t-\t%s\t-\n' % (ch, As, S, exp, s3, len(t3), h3))
    out.flush()
