"""PT019-Q111 (Hesper, A03) run111.py -- TEST driver for the real CL7 chain cl7chain/g2cl7.py (built by mk_cl7chain.py).
usage: python3 -I run111.py MODE SEED N OUTPREFIX      MODE in chain | stress | edge | w6 (same modes/args as Q058 g2.py)
Writes OUTPREFIX.out (the chain's stdout, comparable to Q058 chain7a/b.out, stress7.out, edge7.out, w6.out),
OUTPREFIX.calls.tsv (every real A49 / C45 call: site, input, branch/route, time) and OUTPREFIX.stats (counters).
Passive counters only: d4cl7.witness calls (pair-phase hits = calls - c45 fallbacks), threefcl7.certify routes.
chain mode only: an exception inside one chain_zr is recorded (EXC row, chain counted as failed) and the sample continues,
so that one failure does not hide the rest; the count of such rows is reported (0 expected)."""
import sys, os, time, io, contextlib, platform, collections, json, traceback
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'cl7chain'))
mode, seed, n, pre = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
import cl7bind as CLB, g2cl7 as G, threefcl7 as T, d4cl7 as D4
assert G.threef is T and G.d4 is D4 and T.d4 is D4 and G.CLB is CLB and T.CLB is CLB and D4.CLB is CLB
EXTRA = collections.Counter(); EXC = []
_wit = D4.witness
def wit(u):
    EXTRA['d4.witness.calls'] += 1; return _wit(u)
D4.witness = wit
_cert = T.certify
def cert(u, A, x):
    r = _cert(u, A, x); EXTRA['certify.route.' + r[0]] += 1; return r
T.certify = cert
if mode == 'chain':
    _cz = G.chain_zr
    def cz(u, A, x, log):
        try: return _cz(u, A, x, log)
        except Exception as e:
            EXC.append((u, type(e).__name__, repr(e)[:300], traceback.format_exc()[-1500:])); log.append('EXC %s' % type(e).__name__)
            return 0, 0, 'EXC'
    G.chain_zr = cz
buf = io.StringIO(); t0 = time.time()
with contextlib.redirect_stdout(buf):
    {'chain': G.mode_chain, 'stress': G.mode_stress, 'edge': G.mode_edge, 'w6': G.mode_w6}[mode](seed, n)
wall = time.time() - t0
open(pre + '.out', 'w').write(buf.getvalue())
with open(pre + '.calls.tsv', 'w') as f:
    f.write('# %s\n' % CLB.BIND); f.write('site\tinput\tbranch_or_route\ttime\n')
    for r in CLB.REC: f.write('\t'.join(r) + '\n')
st = dict(mode=mode, seed=seed, n=n, wall_s=round(wall, 1), python=platform.python_version(), recursionlimit=sys.getrecursionlimit(),
          bind=CLB.BIND, counters=dict(sorted(CLB.CNT.items())), extra=dict(sorted(EXTRA.items())), max_input=dict(CLB.MAXIN),
          pair_phase_hits=EXTRA['d4.witness.calls'] - CLB.CNT['c45.calls'], chain_exceptions=len(EXC), exc=EXC[:20])
open(pre + '.stats', 'w').write(json.dumps(st, indent=1, default=str) + '\n')
sys.stderr.write('done %s %d %d wall %.0fs exc %d\n' % (mode, seed, n, wall, len(EXC)))
