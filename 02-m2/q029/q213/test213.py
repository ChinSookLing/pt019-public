"""PT019-Q213 (Hesper, A03) test213.py -- XS0-REACH: is the Q210/Q211 XS[0] table call (d4.witness -> plane7.family_prep on the
rank-3 family fam(Q), x = (3,5,11)) reachable from the frozen CL7 dispatch, and how big can a naturally reached family table get?
WEB OFF, stdlib only:  python3 -I -B -u test213.py SECTION [ARGS]   (no frozen file is changed; no generated module file)
 A E CFG          XS[0] at Q = 2^E: u = sorted(fam(Q) x) = Q v1 + v0, v1 = (0,0,0,0,3,3), v0 = (3,5,11,14,5,8); the A00 method
                  (frozen g7.entry, g7.d_fails_all, g7.lifts, g7.rank) + exact height check (every lift kills v1 and v0), then the
                  full frozen dispatch7.dispatch7(u) (CFG frozen = cl7chain_v4 as frozen; CFG v5 = cl7chain_v5-test via q211/swap211).
 BND              the a-priori bound for the dim 4 / dim 5 rank-2 exits (Hadamard on lifts -> Pluecker -> HNF entries).
 S KIND E SEED N  natural sample at Q = 2^E through the frozen dispatch7 (cl7chain_v4): KIND xs0 = the XS[0] speed pattern
                  u = Q v1 + v0 (single u); pair = u = Q v1 + v0 with random small (v1, v0); chain = mode_chain generator with x0 ~ Q
                  (A0 entries 0..3, x0 in [Q/8, Q/4], any dim L); low = the chain generator kept only when dim L <= 3.  Per input: dim, route, rank-2 tail L, |x|_1, 21L,
                  family table size (number of plane7 polygons built by family_prep, 0 if the table route is not taken)."""
import sys, os, hashlib, random, signal, itertools, math
from math import gcd
R = '/tmp/pt019a/02-m2/q029'; V4 = R + '/q132/cl7chain_v4'
def h16(s): return hashlib.sha256(str(s).encode()).hexdigest()[:16]

def setup(cfg):
    if cfg == 'v5':
        sys.path.insert(0, R + '/q211'); import swap211; swap211.setup(banner=False)
    else:
        sys.path.insert(0, V4)
    import dispatch7 as DP, plane7 as P7, g7, d4cl7, threefcl7
    for f in (DP.__file__, P7.__file__, g7.__file__, DP.G.__file__):
        print('module', os.path.relpath(os.path.realpath(f), '/'), hashlib.sha256(open(f, 'rb').read()).hexdigest())
    TAB = []; _fp = P7.family_prep
    def family_prep(A):                       # in-memory recorder only (same object returned); counts the table polygons
        t = _fp(A); TAB.append((tuple(tuple(r) for r in A), len(t))); return t
    P7.family_prep = family_prep              # d4cl7 calls P7.r7_read -> module-global family_prep: recorder sees every call
    CERT = []; _c = threefcl7.certify
    def certify(u, A, x):                     # in-memory recorder of the rank-2 tail handed to certify (A, x unchanged)
        CERT.append((tuple(map(tuple, A)), tuple(x))); return _c(u, A, x)
    threefcl7.certify = certify; DP.T.certify = certify; DP.G.threef.certify = certify
    return DP, P7, g7, TAB, CERT

class Slow(Exception): pass
def _alarm(*_): raise Slow('time budget')

def run_dispatch(DP, P7, TAB, CERT, u, budget):
    TAB.clear(); CERT.clear(); P7._CACHE.clear()
    signal.signal(signal.SIGALRM, _alarm); signal.alarm(budget)
    try: out = DP.dispatch7(u, []); res = 'ok'
    except Slow: out, res = None, 'NOT FINISHED (budget %d s)' % budget
    except MemoryError: out, res = None, 'NOT FINISHED (MemoryError, 2 GB cap)'
    except Exception as ex: out, res = None, '%s %s' % (type(ex).__name__, str(ex)[:80])
    signal.alarm(0)
    tail = CERT[-1] if CERT else None
    L = max(abs(a) + abs(b) for a, b in tail[0]) if tail else None
    x1 = abs(tail[1][0]) + abs(tail[1][1]) if tail else None
    tsz = sum(n for _, n in TAB)
    return out, res, tail, L, x1, tsz

def A(e, cfg):
    print('== A XS[0] reach, Q=2^%d, config %s' % (e, cfg))
    DP, P7, g7, TAB, CERT = setup(cfg)
    Q = 2 ** e; fam = [[1, 0, 0], [0, 1, 0], [Q, 1, 0], [Q + 1, 1, 0], [0, 0, 1], [1, 0, 1]]; x = [3, 5, 11]
    u = sorted(sum(a * b for a, b in zip(r, x)) for r in fam)
    v1, v0 = [0, 0, 0, 0, 3, 3], [3, 5, 11, 14, 5, 8]
    assert u == [Q * a + b for a, b in zip(v1, v0)]
    print('u = Q*%s + %s = %s' % (v1, v0, u if e < 60 else 'sha:' + h16(u)))
    E7 = g7.entry(u); dfa = g7.d_fails_all(u); lv = g7.lifts(u); d = g7.rank(list(lv))
    kill = all(sum(p * q for p, q in zip(h, v1)) == 0 and sum(p * q for p, q in zip(h, v0)) == 0 for h in lv)
    hmax = max(max(map(abs, h)) for h in lv)
    bound0 = 23 * sum(v0)                      # |h . v0| <= 23 * |v0|_1 = 1058 < 3Q <= |Q h.v1| whenever h.v1 != 0 (h.v1 in 3Z)
    print('E7=%s all15(d)fail=%s lifts=%d dimL=%d max|h|=%d lifts-sha=%s | every lift kills v1 and v0: %s (|h.v0| <= %d < 3Q)'
          % (E7, dfa, len(lv), d, hmax, h16(sorted(lv)), kill, bound0))
    fr = [[r[c] for r in sorted(fam, key=lambda r: sum(a * b for a, b in zip(r, x)))] for c in range(3)]
    inLam = [all(sum(h[k] * col[k] for k in range(6)) == 0 for h in lv) for col in fr]
    print('fam(Q) columns (sorted rows) orthogonal to all lifts: %s  -> Lambda_fam (rank 3) %s L^perp (rank %d)'
          % (inLam, 'inside' if all(inLam) else 'NOT inside', 6 - d))
    out, res, tail, L, x1, tsz = run_dispatch(DP, P7, TAB, CERT, u, 600)
    if out:
        print('dispatch7: dim %d route %s how %s a/D sha %s eq %s' % (out['dim'], out['route'], out['how'], h16('%d/%d' % (out['a'], out['D'])), out['eq']))
    else: print('dispatch7: %s' % res)
    print('rank-2 tail handed to certify: A=%s x=%s L=%s |x|_1=%s 21L=%s | family_prep calls %d, table polygons %d | fam(Q) passed to chain_zr: %s'
          % (tail[0] if tail else None, tail[1] if tail and e < 60 else ('sha:' + h16(tail[1]) if tail else None), L, x1 if e < 60 else
             'about 2^%.2f' % (x1.bit_length() - 1) if x1 else x1, 21 * L if L else None, len(TAB), tsz, 'no (dim %d route)' % d))
    print('A', 'NOT REACHED (XS[0] table call)' if out and out['how'] != 'table' and not TAB else 'REACHED' if TAB else 'UNDECIDED')

def BND():
    print('== BND dim 4 / dim 5 exits')
    C = 954 ** 2
    print('lift norm^2 <= 4*4^2 + 23^2 + 19^2 = 954; det(L_sat) <= det(<4 lifts>) <= 954^2 = %d (Hadamard) = det(Lambda) = |Pluecker|_2' % C)
    print('HNF (g7.hnf2, 0 <= row1[c2] < d2): every entry <= C, so L = max |a|+|b| <= 2C = %d; table route needs |x|_1 <= 21L, so'
          ' max u <= L |x|_1 <= 21 L^2 <= %d (2^%.2f)' % (2 * C, 21 * (2 * C) ** 2, math.log2(21 * (2 * C) ** 2)))

def S(kind, e, seed, n):
    print('== S natural sample kind=%s Q=2^%d seed=%d n=%d' % (kind, e, seed, n))
    DP, P7, g7, TAB, CERT = setup('frozen')
    Q = 2 ** e; rng = random.Random(1000 * e + seed); got = 0; tries = 0; agg = {}; tmax = 0; Lmax = 0
    while got < n and tries < 400 * n:
        tries += 1
        if kind == 'xs0':
            v1, v0 = [0, 0, 0, 0, 3, 3], [3, 5, 11, 14, 5, 8]; u = sorted(Q * a + b for a, b in zip(v1, v0))
            if tries > 1: break
        elif kind == 'pair':
            v1 = [rng.randint(0, 3) for _ in range(6)]; v0 = [rng.randint(-20, 20) for _ in range(6)]
            u = sorted(Q * a + b for a, b in zip(v1, v0))
        else:
            r = 6 - rng.choice((1, 2, 3)); A0 = [[rng.randint(0, 3) for _ in range(r)] for _ in range(6)]
            x0 = [rng.randint(Q // 8, Q // 4) for _ in range(r)]; u = sorted(sum(a * b for a, b in zip(rw, x0)) for rw in A0)
        if u[0] <= 0 or len(set(u)) < 6 or u[-1] <= 32: continue
        g = 0
        for v in u: g = gcd(g, v)
        if g != 1 or not g7.entry(u) or not g7.d_fails_all(u): continue
        if kind == 'low':                        # chain generator, kept only when dim L <= 3 (the G2.chain_zr route)
            lv = g7.lifts(u)
            if (g7.rank(list(lv)) if lv else 0) > 3: continue
        out, res, tail, L, x1, tsz = run_dispatch(DP, P7, TAB, CERT, u, 300)
        got += 1; how = out['how'] if out else res.split()[0]; dim = out['dim'] if out else '?'
        k = (dim, how); agg[k] = agg.get(k, 0) + 1; tmax = max(tmax, tsz); Lmax = max(Lmax, L or 0)
        print('u=%s max u=2^%.2f dim %s how %s | tail L=%s |x|_1=%s 21L=%s | table polygons %d%s' % (
            h16(u), math.log2(u[-1]), dim, how, L, x1, 21 * L if L else None,
            tsz, '' if out else ' | ' + res))
    print('S-SUM kind=%s Q=2^%d inputs=%d tries=%d (dim,route) %s | max tail L %d | max table polygons %d'
          % (kind, e, got, tries, dict(sorted(agg.items(), key=str)), Lmax, tmax))

class Reached(Exception): pass

def U(e, cfg, build):
    """Q212-A00 sec. 4 local Omega(Q) example: A* = ((1,0),(0,1),(1,1),(2,1),(Q-2,1),(Q-1,1)), x* = (1,2), u = (1,2,3,4,Q,Q+1) given to
    the frozen natural dispatch7 as six speeds.  Reports the A00 chain links: u, E7, all-15 (d) fail, lifts and dim L, the family
    (A, x) actually handed to certify, A x = u, |x|_1 <= 21L, and whether that A is A*.  build=1: let family_prep build (small Q);
    build=0: family_prep intercepted at entry (Reached), layer work bound by table_work.  Also the local (non-dispatch) call
    plane7.family_prep(A*) size for build=1."""
    print('== U A00 local example, Q=2^%d config=%s build=%d' % (e, cfg, build))
    DP, P7, g7, TAB, CERT = setup(cfg)
    Q = 2 ** e; Ast = ((1, 0), (0, 1), (1, 1), (2, 1), (Q - 2, 1), (Q - 1, 1)); xst = (1, 2)
    u = [a * xst[0] + b * xst[1] for a, b in Ast]; assert u == [1, 2, 3, 4, Q, Q + 1]
    pu = lambda v: v if e < 40 else 'Q*%s+%s' % ([w // Q for w in v], [w % Q for w in v])
    print('u = %s' % pu(u))
    try: DP.DOM.check_u(u, 'U'); dom = 'ok'
    except Exception as ex: dom = '%s %s' % (type(ex).__name__, ex)
    E7 = g7.entry(u); dfa = g7.d_fails_all(u) if E7 else None; lv = g7.lifts(u); d = g7.rank(list(lv)) if lv else 0
    print('dom7.check_u %s | E7=%s all15(d)fail=%s | lifts=%d dimL=%d lifts-sha=%s' % (dom, E7, dfa, len(lv), d, h16(sorted(lv))))
    if not E7 or not dfa:
        print('U FIRST MISSING LINK: %s (dispatch7 raises DomainError7 before any route; table call NOT REACHED)'
              % ('E7 false' if not E7 else 'some (d) holds')); return
    if not build:
        def stop(A): raise Reached(tuple(tuple(r) for r in A))
        P7.family_prep = stop
    TAB.clear(); CERT.clear(); P7._CACHE.clear(); log = []
    signal.signal(signal.SIGALRM, _alarm); signal.alarm(900)
    try: out = DP.dispatch7(u, log); res = 'ok dim %d route %s how %s a/D sha %s' % (out['dim'], out['route'], out['how'], h16('%d/%d' % (out['a'], out['D'])))
    except Reached as ex: res = 'REACHED family_prep (intercepted)'
    except Slow: res = 'NOT FINISHED (900 s)'
    except MemoryError: res = 'NOT FINISHED (MemoryError)'
    except Exception as ex: res = '%s %s' % (type(ex).__name__, str(ex)[:80])
    signal.alarm(0)
    print('dispatch7: %s | log: %s' % (res, ' ; '.join(l[:150] for l in log)))
    if CERT:
        A, x = CERT[-1]; L = max(abs(a) + abs(b) for a, b in A); x1 = abs(x[0]) + abs(x[1])
        Ax = [a * x[0] + b * x[1] for a, b in A]
        print('tail A=%s x=%s | Ax=u %s | L=%d |x|_1=%d 21L=%d table threshold met %s | A == A* %s | family_prep calls %d, table polygons %d'
              % (A if e < 40 else 'sha:' + h16(A), x if e < 40 else 'sha:' + h16(x), Ax == u, L, x1, 21 * L, x1 <= 21 * L,
                 tuple(map(tuple, A)) == Ast, len(TAB), sum(n for _, n in TAB)))
    if build:
        P7._CACHE.clear(); signal.alarm(900)
        try: print('local (not dispatch) plane7.family_prep(A*) polygons: %d' % len(P7.polygons(Ast)))
        except Exception as ex: print('local family_prep(A*): %s' % type(ex).__name__)
        signal.alarm(0)
    else:
        tw = table_work(Ast); print('local A* layer bound (table_work): first row above 10^6 at index %d, prefix polygons %d, that layer %d polygons' % (tw[0], tw[2], tw[3]) if tw else 'local A*: no row above 10^6')

def W(e, cfg, seed, n, maxtries):
    """large Q: natural 'low' inputs (chain generator, dim L <= 3) through the full dispatch7 under CFG; plane7.family_prep is
    intercepted AT ENTRY (raises Reached before any polygon is built), so the run shows whether the table call is reached and with
    which A; the work of that call is bounded below by the exact layer size after the first row with |a|+|b| > 10^6 (q211 method:
    frozen plane7.polygons on the prefix rows, Lemma W window count on that row)."""
    print('== W large-Q natural reach kind=low Q=2^%d config=%s seed=%d n=%d' % (e, cfg, seed, n))
    DP, P7, g7, TAB, CERT = setup(cfg)
    def stop(A): raise Reached(tuple(tuple(r) for r in A))
    import d4cl7; d4cl7.P7.family_prep = stop
    P7.family_prep = stop
    Q = 2 ** e; rng = random.Random(1000 * e + seed); got = 0; tries = 0; agg = {}; reach = 0
    while got < n and tries < maxtries:
        tries += 1
        r = 6 - rng.choice((1, 2, 3)); A0 = [[rng.randint(0, 3) for _ in range(r)] for _ in range(6)]
        x0 = [rng.randint(Q // 8, Q // 4) for _ in range(r)]; u = sorted(sum(a * b for a, b in zip(rw, x0)) for rw in A0)
        if u[0] <= 0 or len(set(u)) < 6 or u[-1] <= 32: continue
        g = 0
        for v in u: g = gcd(g, v)
        if g != 1 or not g7.entry(u) or not g7.d_fails_all(u): continue
        lv = g7.lifts(u); d = g7.rank(list(lv)) if lv else 0
        if d > 3: continue
        got += 1; CERT.clear(); log = []
        try: out = DP.dispatch7(u, log); res = 'ok ' + out['how']
        except Reached as ex: out = None; res = 'REACHED family_prep'; At = ex.args[0]
        except Exception as ex: out = None; res = '%s %s' % (type(ex).__name__, str(ex)[:70])
        key = res.split()[0] if not res.startswith('ok') else res; agg[key] = agg.get(key, 0) + 1
        tail = CERT[-1] if CERT else None; L = max(abs(a) + abs(b) for a, b in tail[0]) if tail else None
        x1 = abs(tail[1][0]) + abs(tail[1][1]) if tail else None
        extra = ''
        if res.startswith('REACHED'):
            reach += 1
            tw = table_work(At)
            extra = ' | A sha %s, first row |a|+|b|>10^6 at index %s, prefix polygons %s, that layer has %s polygons (log2 %.2f)' % (
                h16(At), tw[0], tw[2], tw[3], math.log2(tw[3])) if tw else ' | A sha %s (no row above 10^6)' % h16(At)
        print('u=%s log2(max u)=%.2f dim %d -> %s | tail L=%s (log2 %.2f) |x|_1=%s 21L=%s%s' % (
            h16(u), math.log2(u[-1]), d, res, L, math.log2(L) if L else 0, x1 if not x1 or x1 < 10 ** 12 else 'about 2^%.2f' % math.log2(x1),
            21 * L if L and L < 10 ** 12 else ('about 2^%.2f' % math.log2(21 * L) if L else None), extra))
    print('W-SUM Q=2^%d config=%s inputs=%d tries=%d outcomes %s | table call reached %d' % (e, cfg, got, tries, dict(sorted(agg.items())), reach))

def table_work(At, big=10 ** 6):
    """= q211/test211.py table_work (copied verbatim in logic): exact layer size after the first row with |a|+|b| > big."""
    import plane7 as P7
    from math import ceil, floor
    rows = [tuple(r) for r in At]; j = next((i for i, (a, b) in enumerate(rows) if abs(a) + abs(b) > big), None)
    if j is None: return None
    res = P7.polygons(tuple(rows[:j])); a, b = rows[j]; vals = [0, a, a + b, b]; lo, hi = min(vals), max(vals) - 1; n = 0
    for lab, P in res:
        fs = [a * x + b * y for x, y in P]; k0 = max(lo, ceil(min(fs) - (1 - P7.TAU))); k1 = min(hi, floor(max(fs) - P7.TAU))
        n += max(0, k1 - k0 + 1)
    return j, rows[j], len(res), n

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'A': A(int(a[1]), a[2])
    elif a[0] == 'BND': BND()
    elif a[0] == 'U': U(int(a[1]), a[2], int(a[3]))
    elif a[0] == 'W': W(int(a[1]), a[2], int(a[3]), int(a[4]), int(a[5]))
    else: S(a[1], int(a[2]), int(a[3]), int(a[4]))
