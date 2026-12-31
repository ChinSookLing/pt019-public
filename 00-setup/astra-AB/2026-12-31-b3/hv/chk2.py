"""Hesper exact spot checks, Scenes 206-261."""
import sys, random; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from lib import *
R = []
def ok(tag, cond, note=''):
    R.append((tag, bool(cond), note)); print(('OK  ' if cond else 'FAIL'), tag, note)
fold = lambda V, D: sorted({min(v % D, D - v % D) for v in V})
# 206
V = (1, 7, 8, 23, 24)
ok('206 fold D=31 -> (1,7,8)', fold(V, 31) == [1, 7, 8])
ok('206 s=7/15 folds 7,4,4 /15', [d(w * F(7, 15)) for w in (1, 7, 8)] == [F(7, 15), F(4, 15), F(4, 15)])
ok('206 14/31: speed7 5/31', d(7 * F(14, 31)) == F(5, 31) and height(V, F(14, 31)) < F(1, 6))
ok('206 15/31: speed8 4/31', d(8 * F(15, 31)) == F(4, 31) and height(V, F(15, 31)) < F(1, 6))
ok('206 table V solvable', h_exact(V)[0] >= F(1, 6), str(h_exact(V)))
# 210
ok('210 harmonic 56/465>1/12', F(56, 31 * 15) == F(56, 465) > F(1, 12))
ok('210 31/30 and 124/15', F(31) * (F(1, 5) - F(1, 6)) == F(31, 30) and F(31) * (F(3, 5) - F(2, 6)) == F(124, 15))
for L in (1, 16, 31, 2):
    VL = (1, 7 * L, 8 * L, 23 * L, 24 * L)
    ok(f'210 family L={L} fold mod 31L', fold(VL, 31 * L) == sorted({1, 7 * L, 8 * L}))
# 211/213: D=21, W=(2,3,7) thr 1/5 ; strict companion folds at most 3/21 for 2,3
ok('211 max strict companion residue', max(k for k in range(11) if F(k, 21) < F(1, 6)) == 3)
# 215
V = (3, 10, 11, 14, 15)
ok('215 fold D=25 -> (3,10,11)', fold(V, 25) == [3, 10, 11])
S = safe((3, 10, 11), F(1, 5))
want = [(F(1, 15), F(4, 55)), (F(21, 50), F(24, 55)), (F(31, 55), F(29, 50)), (F(51, 55), F(14, 15))]
ok('215 listed safe intervals present', all(any(l <= a and b <= r for l, r in S) for a, b in want), str([(str(a), str(b)) for a, b in S]))
ok('215 42*21/50 -> 9/25', d(42 * F(21, 50)) == F(9, 25))
ok('216 25K=110+10B: K=6,B=4', 25 * 6 == 110 + 10 * 4 and F(21, 5) <= 6)
# 216 claim: ||14 s|| <= 1/15 on [1/15,4/55] and <=3/25 on [21/50,24/55]? check endpoints & breakpoints
def maxd(v, a, b):
    pts = [a, b] + [F(2 * k + 1, 2 * v) for k in range(v) if a <= F(2 * k + 1, 2 * v) <= b]
    return max(d(v * t) for t in pts)
ok('216 ||14s|| on [1/15,4/55] <= 1/15', maxd(14, F(1, 15), F(4, 55)) <= F(1, 15), str(maxd(14, F(1, 15), F(4, 55))))
ok('216 ||14s|| on [21/50,24/55] <= 3/25', maxd(14, F(21, 50), F(24, 55)) <= F(3, 25), str(maxd(14, F(21, 50), F(24, 55))))
ok('215 table solvable at 1/4', [d(v * F(1, 4)) for v in V] == [F(1, 4), F(1, 2), F(1, 4), F(1, 2), F(1, 4)])
# 218
S = safe((2, 6, 7, 9), F(1, 6))
want = [(F(1, 12), F(5, 54)), (F(7, 36), F(11, 54)), (F(13, 54), F(11, 42))]
ok('218 V8 D=18 intervals', all(w in S for w in want), str([(str(a), str(b)) for a, b in S if a < F(1, 2)]))
ok('218 1/5 in 2nd, 1/4 in 3rd; [13/54,7/27] len 1/54', F(7, 36) <= F(1, 5) <= F(11, 54) and F(13, 54) <= F(1, 4) <= F(11, 42) and F(7, 27) - F(13, 54) == F(1, 54))
ok('218 grid neighbours fail (1/5,1/4) and I inside one cell', all(max(height(V8, F(k, 18)) for k in (floor(t * 18), ceil(t * 18))) < F(1, 8) for t in (F(1, 5), F(1, 4), F(13, 54), F(7, 27))))
ok('218 p/54<2/6 -> p<18 ; lcm=20', F(2, 6) * 54 == 18 and lcm(4, 5) == 20)
# 219
W41 = (1, 7, 11, 12, 13, 15, 17, 20)
S = safe(W41, F(1, 10))
ok('219 [3/28,1/9] in safe(W,1/10)', any(l <= F(3, 28) and F(1, 9) <= r for l, r in S))
ok('219 1/8 safe too', height(W41, F(1, 8)) >= F(1, 10))
ok('219 grid 4/41,5/41 third'' heights 2/41,3/41', (height(THIRD, F(4, 41)), height(THIRD, F(5, 41))) == (F(2, 41), F(3, 41)), str((height(THIRD, F(4, 41)), height(THIRD, F(5, 41)))))
ok('219 1/9-3/28=1/252; 252/5', F(1, 9) - F(3, 28) == F(1, 252) and F(2, 10) * 252 == F(252, 5))
# 221 lemma random test: q<=Nk, d(vt)<1/N, d(kvt)<1/N -> q|v
bad = 0; tested = 0
for N in range(3, 10):
    for k in range(1, N):
        for q in range(1, N * k + 1):
            for a in range(1, q):
                if gcd(a, q) != 1: continue
                for v in range(1, 3 * q + 1):
                    t = F(a, q)
                    if d(v * t) < F(1, N) and d(k * v * t) < F(1, N):
                        tested += 1
                        if v % q: bad += 1
ok('221 lemma exhaustive N<=9', bad == 0, f'cases={tested} bad={bad}')
# 222
U = (2, 6, 7, 9, 12, 16)
ok('222 three times safe for U at 1/8', [height(U, t) for t in (F(1, 5), F(1, 14), F(5, 14))] == [F(1, 5), F(1, 7), F(1, 7)], str([height(U, t) for t in (F(1, 5), F(1, 14), F(5, 14))]))
ok('222 window 1/5±3/640 safe for U', height(U, F(1, 5) - F(3, 640)) >= F(1, 8) and height(U, F(1, 5) + F(3, 640)) >= F(1, 8) and any(l <= F(1, 5) - F(3, 640) and F(1, 5) + F(3, 640) <= r for l, r in safe(U, F(1, 8))))
ok('222 v*3/320<2/8 -> v<80/3 ; 70>80/3', F(2, 8) / F(3, 320) == F(80, 3) and 70 > F(80, 3))
# Astra review: full safe interval containing 1/5
comp = [c for c in safe(U, F(1, 8)) if c[0] <= F(1, 5) <= c[1]]
ok('222 (Astra rev) component [25/128,5/24]', comp == [(F(25, 128), F(5, 24))], str(comp))
# 223 nine witnesses (docx table)
U10 = THIRD[1:]
wit = [(59, 6, 5, 6, 9), (61, 11, 6, 6, 13), (67, 5, 6, 8, 7), (71, 7, 6, 6, 16), (73, 23, 7, 9, 10), (83, 1, 7, 9, 8), (97, 35, 9, 15, 12), (101, 16, 9, 9, 10), (107, 18, 9, 9, 11)]
for q, a, k, n1, n2 in wit:
    h1, h2 = height(U10, F(a, q)), height(U10, F(k * a, q))
    ok(f'223 q={q} a={a} k={k}', (h1, h2) == (F(n1, q), F(n2, q)) and 12 * min(n1, n2) >= q and q <= 12 * k and 1 <= k <= 11, f'got {h1*q},{h2*q}')
Q = 1
for w in wit: Q *= w[0]
ok('223 product = 108740878256770223', Q == 108740878256770223)
ok('223 H = 36B+235621 = 41588223233592421', M3 == 41588223233592421)
ok('223 29/71 min 16/71', height(U10, F(29, 71)) == F(16, 71) and (6 * 7) % 71 == 42 and (42 + 29) % 71 == 0, str(height(U10, F(29, 71))))
ok('223 Q>H contradiction', Q > M3)
# 226 family check: V=(1..N-3,v,M) J safe for first N-3; t=1/(N-2) others safe
bad = 0
for N in range(4, 11):
    first = tuple(range(1, N - 2))
    J = (F(1, N), F(N - 1, N * (N - 3))) if N > 3 else None
    if N - 3 >= 1:
        if not any(l <= J[0] and J[1] <= r for l, r in safe(first, F(1, N))): bad += 1
    Mmin = 2 * (N - 2) * (N - 3)
    for M in range(max(Mmin, 1), Mmin + 40):
        if not (height(first, F(1, N - 2)) >= F(1, N) and d(F(M, N - 2)) >= F(1, N) or d(F(M, N - 2)) < F(1, N)):
            bad += 1
ok('226 J safe for 1..N-3 (N=5..10)', bad == 0, f'bad={bad}')
# 230
U = (2, 6, 7, 9, 16, 20)
ok('230 47/128 and 13/32 min 1/8', height(U, F(47, 128)) == F(1, 8) and height(U, F(13, 32)) == F(1, 8))
ok('230 12*5/128 -> 15/32 > 2/8', d(12 * F(5, 128)) == F(15, 32) > F(2, 8) and F(13, 32) - F(47, 128) == F(5, 128))
# 232
tau = F(1, 12 * B3)
ok('232 offsets<=1586971 ; others ||u tau||<1/132', max(OFF) == 1586971 and all(d(u * tau) < F(1, 132) for u in THIRD[1:]))
ok('232 ||B tau||=1/12', d(B3 * tau) == F(1, 12))
ok('232 B value', B3 == 1155228423148800)
# 233 V8 expressions coefficient sum <=3
exprs = {2: {9: 1, 7: -1}, 6: {2: 3}, 7: {9: 1, 2: -1}, 9: {7: 1, 2: 1}, 12: {6: 2}, 16: {7: 1, 9: 1}, 20: {2: 1, 9: 2}}
ok('233 identities & L1<=3 & other rows only', all(sum(c * u for u, c in e.items()) == v and sum(abs(c) for c in e.values()) <= 3 and v not in e for v, e in exprs.items()))
ok('233 3/56<1/8', F(3, 56) < F(1, 8))
# 239 two expressions per row; pairs except (7,9) have a <=3-term rep avoiding both
from itertools import product, combinations
def reps(v, avoid):
    rows = [u for u in V8 if u not in avoid]
    for cs in product(range(-3, 4), repeat=len(rows)):
        if sum(abs(c) for c in cs) <= 3 and sum(c * u for c, u in zip(cs, rows)) == v: return True
    return False
fails = [p for p in combinations(V8, 2) if not (reps(p[0], p) and reps(p[1], p))]
ok('239 only (7,9) lacks <=3-term reps', fails == [(7, 9)], str(fails))
ok('239 9/(112K)<1/(8K)', F(9, 112) < F(1, 8))
# 240
U = tuple(v for v in V8 if v != 9)
ok('240 V8\\9 at 1/9 >= 1/7', height(U, F(1, 9)) >= F(1, 7), str(height(U, F(1, 9))))
ok('240 ||7/9||=2/9<3/8 ; 2/9>1/7', d(F(7, 9)) == F(2, 9) < F(3, 8) and F(2, 9) > F(1, 7))
# 243
tab = [[d(u * s) for u in (2, 6, 12, 16, 20)] for s in (F(1, 7), F(5, 7))]
ok('243 table', tab == [[F(2, 7), F(1, 7), F(2, 7), F(2, 7), F(1, 7)], [F(3, 7), F(2, 7), F(3, 7), F(3, 7), F(2, 7)]], str(tab))
ok('243 sides s±1/2 safe for U', all(height((2, 6, 12, 16, 20), s + F(1, 2)) >= F(1, 8) for s in (F(1, 7), F(5, 7))))
# 245
U = (2, 8, 10, 12, 14, 16, 18, 20, 22)
ok('245 a=3/17,b=4/17 min 2/17', height(U, F(3, 17)) == F(2, 17) and height(U, F(4, 17)) == F(2, 17))
ok('245 3a+2b=1', 3 * F(3, 17) + 2 * F(4, 17) == 1)
# 246 table
Lmax = lambda N: max(x for x in range(1, N // 2 + 1) if x % 2)
ok('246 table', [Lmax(n) for n in (6, 9, 10, 13, 14, 17, 18, 21, 100)] == [3, 3, 5, 5, 7, 7, 9, 9, 49])
# 249
U = (2, 4, 6, 10, 14); tau = F(1, 2) + F(1, 784)
ok('249 max ||u tau||=1/56', max(d(u * tau) for u in U) == F(1, 56))
ok('249 7,9 moves >2/8', d(7 * tau) > F(2, 8) and d(9 * tau) > F(2, 8))
ok('249 3*260/980<1 ; (160+160-260)/980>0', 3 * 260 < 980 and 160 + 160 - 260 > 0)
# 250
ok('250 1/16+1/16-1/8=0', F(1, 16) + F(1, 16) - F(1, 8) == 0)
# 252
U = (1, 3, 5, 6, 7)
for s, t, L, Rr in ((F(1, 8), F(7, 20), F(-9, 40), F(19, 40)), (F(3, 4), F(1, 8), F(5, 8), F(7, 8))):
    ok(f'252 s={s} tau={t}', s - t == L and s + t == Rr and all(height(U, x) >= F(1, 8) for x in (L, s, Rr)) and d(2 * t) >= F(2, 8) and d(4 * t) >= F(2, 8), str([height(U, x) for x in (L, s, Rr)]))
ok('252 1/8+1/8+3/4=1', F(1, 8) + F(1, 8) + F(3, 4) == 1)
# 253 third''
v, w = B3, 12 * B3 + 1344421
ok('253 mod41 11,40', (v % 41, w % 41) == (11, 40), str((v % 41, w % 41)))
U9 = tuple(u for u in THIRD if u not in (v, w))
for s, t, nums, vw in ((F(13, 41), F(14, 41), (7, 5, 4), (10, 14)), (F(14, 41), F(13, 41), (7, 4, 4), (20, 13))):
    got = tuple(height(U9, x) * 41 for x in (s - t, s, s + t))
    gvw = (d(v * t) * 41, d(w * t) * 41)
    ok(f'253 s={s} tau={t}', got == nums and gvw == vw, f'got {got} vw {gvw}')
ok('253 13+14+14=41', 13 + 14 + 14 == 41)
# 255
V = (1, 2, 3, 5, 6, 7, 8)
ok('255 9/40 numerators', [d(v * F(9, 40)) * 40 for v in V] == [9, 18, 13, 5, 14, 17, 8])
ok('256 2*7/64+31/40=159/160 ; D=13440', 2 * F(7, 64) + F(31, 40) == F(159, 160) and 2 * 8 * lcm(*V) == 13440)
# 258/259
U = (1, 2, 3, 6, 8)
ok('258 U at 10,15,20 /70', [height(U, F(k, 70)) for k in (10, 15, 20)] == [F(10, 70), F(15, 70), F(10, 70)], str([height(U, F(k, 70)) for k in (10, 15, 20)]))
ok('258 7tau=35/70 5tau=25/70<3/8', d(7 * F(5, 70)) == F(35, 70) and d(5 * F(5, 70)) == F(25, 70) < F(3, 8))
U = (2, 3, 5, 6, 8)
ok('259 U at 6,30,54 /70', [height(U, F(k, 70)) for k in (6, 30, 54)] == [F(12, 70), F(10, 70), F(10, 70)], str([height(U, F(k, 70)) for k in (6, 30, 54)]))
ok('259 7tau=28/70 tau=24/70', d(7 * F(24, 70)) == F(28, 70) and d(F(24, 70)) == F(24, 70) < F(3, 8))
ok('259 s\'=2s', F(30, 70) == 2 * F(15, 70))
# 259 note: ||7s||>3/8 => ||14 s||<1/4 (doubling)
ok('259 actual ||7*15/70||, ||7*30/70||', (d(7 * F(15, 70)), d(7 * F(30, 70))) == (F(1, 2), F(0)), str((d(7 * F(15, 70)), d(7 * F(30, 70)))))
print('SUMMARY chk2', sum(1 for r in R if r[1]), '/', len(R))
