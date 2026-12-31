"""PT019-Q099 (Hesper, A03) cl7path99.py -- TEST: actual call path of Q058 g2.chain_zr (CL7 entry, g2.py 9be409f3..., frozen,
read-only copy restored from PT019-Q058-A02-SRC.md). Passive wrappers (module attributes rebound in memory; no file edited)
count every call on the path and the size of each loop that depends on the input:
  umn.lrc_time (A49-T01 stand-in: D-scan, D returned => ~D^2/2 trials), d4.witness (C45 stand-in: pair phase then D-scan),
  Z.lll swaps (rank 4 and rank 5 via g1.relation_basis5), Z.lagrange, chain6.zr_readout, g2.w6, g2.umn_r7 tau, M.int_kernel.
The chain output must be byte-identical to chain7a.out / chain7b.out (checked by RUNCL7.sh).
usage: cl7path99.py SEED PER"""
import sys, os, hashlib, collections, time
FROZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'frozen', 'q058')
assert hashlib.sha256(open(os.path.join(FROZ, 'g2.py'), 'rb').read()).hexdigest() == \
    '9be409f3a91ccbb2574ce6dfc8b89f3b055405f9f852fd89c400518e2083bc80'
sys.path.insert(0, FROZ)
import g2, umn, d4, threef, zrd4 as Z, chain6 as C6, g1 as G1
CNT = collections.Counter(); MAX = collections.defaultdict(int); W = []
def wrap(mod, name, post=None):
    f = getattr(mod, name)
    def g(*a, **k):
        CNT['%s.%s' % (mod.__name__, name)] += 1
        r = f(*a, **k)
        if post: post(a, r)
        return r
    setattr(mod, name, g)
def p_lrc(a, r):
    c, D = r; MAX['lrc_time.D'] = max(MAX['lrc_time.D'], D); MAX['lrc_time.trials'] = max(MAX['lrc_time.trials'], D * (D - 1) // 2)
def p_wit(a, r):
    u = a[0]; a_, D = r; pairD = [u[i] + u[j] for i in range(6) for j in range(i + 1, 6)]
    phase = 'pair' if D in pairD else 'scan'; CNT['d4.witness.' + phase] += 1; MAX['d4.witness.D'] = max(MAX['d4.witness.D'], D)
    MAX['d4.witness.5sum-15'] = max(MAX['d4.witness.5sum-15'], 5 * sum(u) - 15); W.append((tuple(u), a_, D, phase))
def p_lll(a, r): MAX['Z.lll.swaps.dim%d' % len(a[0][0])] = max(MAX['Z.lll.swaps.dim%d' % len(a[0][0])], r[1])
wrap(umn, 'lrc_time', p_lrc); wrap(d4, 'witness', p_wit); wrap(d4, 'lr2sq'); wrap(Z, 'lll', p_lll); wrap(Z, 'lagrange')
wrap(C6, 'zr_readout'); wrap(g2, 'w6'); wrap(g2, 'umn_r7'); wrap(g2, 'rel_basis'); wrap(G1, 'relation_basis5')
wrap(Z, 'relation_basis'); wrap(threef, 'certify'); wrap(g2, 'fail_bound'); wrap(g2.M, 'int_kernel')
t0 = time.time(); g2.mode_chain(int(sys.argv[1]), int(sys.argv[2]))
sys.stderr.write('CL7PATH seed=%s per=%s wall=%.0fs\ncalls %s\nmax %s\n' % (sys.argv[1], sys.argv[2], time.time() - t0,
                 dict(sorted(CNT.items())), dict(sorted(MAX.items()))))
for w in W: sys.stderr.write('WIT u=%s a=%d D=%d phase=%s\n' % (','.join(map(str, w[0])), w[1], w[2], w[3]))
