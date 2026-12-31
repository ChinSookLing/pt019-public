"""Hesper exact spot checks, Scenes 171-205."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from lib import *
R = []
def ok(tag, cond, note=''):
    R.append((tag, bool(cond), note)); print(('OK  ' if cond else 'FAIL'), tag, note)

def half(S):  # restrict to [0,1/2]
    return [(l, min(r, F(1, 2))) for l, r in S if l <= F(1, 2)]

# 173: T=(1,2), threshold 1/4, half circle safe = [1/4,3/8]; only w=3 makes it finite
S = half(safe((1, 2), F(1, 4)))
ok('173 E_T', S == [(F(1, 4), F(3, 8))], str(S))
fin = [w for w in range(1, 60) if all(l == r for l, r in half(safe((1, 2, w), F(1, 4))))]
ok('173 unique w=3 (w<60)', fin == [3], str(fin))
ok('173 E_T(3)={1/4}', half(safe((1, 2, 3), F(1, 4))) == [(F(1, 4), F(1, 4))])

# 174: T=(1..q), threshold 1/(q+2): J=[1/(q+2),(q+1)/(q(q+2))] inside safe; only w=q+1 kills J interior
for q in range(2, 9):
    c = F(1, q + 2); T = tuple(range(1, q + 1))
    J = (F(1, q + 2), F(q + 1, q * (q + 2)))
    inS = any(l <= J[0] and J[1] <= r for l, r in safe(T, c))
    kills = [w for w in range(1, 6 * q) if all(not (l < r and max(l, J[0]) < min(r, J[1])) for l, r in safe(T + (w,), c))]
    ok(f'174 q={q}', inS and kills == [q + 1], f'J safe={inS} killers={kills}')

# 175: V=(1..N-2,M) formula
bad = 0
for N in range(4, 13):
    for M in range(1, 300):
        V = tuple(range(1, N - 1)) + (M,)
        t = F(1, N - 1) if M % (N - 1) else F(1, N - 1) - F(1, N * M)
        if height(V, t) < F(1, N): bad += 1
ok('175 formula N=4..12 M<300', bad == 0, f'bad={bad}')

# 176: T=(1,4) thr 1/4 half: [5/16,7/16]; w=1..4 no integer k
ok('176 E_T', half(safe((1, 4), F(1, 4))) == [(F(5, 16), F(7, 16))], str(half(safe((1, 4), F(1, 4)))))
for w in range(1, 5):
    lo, hi = F(7 * w - 4, 16), F(5 * w + 4, 16)
    ok(f'176 w={w} no k', not any(lo <= k <= hi for k in range(-2, 10)), f'[{lo},{hi}]')
# 177
S = half(safe((1, 4, 3), F(1, 4)))
ok('177 E_T(3) contains [5/12,7/16]', any(l <= F(5, 12) and F(7, 16) <= r for l, r in S), str(S))
ok('177 (1,2,3,4) at 2/5', [d(v * F(2, 5)) for v in (1, 2, 3, 4)] == [F(2, 5), F(1, 5), F(1, 5), F(2, 5)])
# 181
S = half(safe((4,), F(1, 4)))
ok('181 E_T speed 4', S == [(F(1, 16), F(3, 16)), (F(5, 16), F(7, 16))], str(S))
ok('181 t=7/20 numerators 7,6,8,4', [d(v * F(7, 20)) * 20 for v in (1, 2, 4, 8)] == [7, 6, 8, 4])
# 182
ok('182 speed 2 at 1/8,1/4,3/8', [d(2 * t) for t in (F(1, 8), F(1, 4), F(3, 8))] == [F(1, 4), F(1, 2), F(1, 4)])
ok('182 (1,2,3,4) safe at 1/5', height((1, 2, 3, 4), F(1, 5)) == F(1, 5))
# 183: standard table: safe points exactly a/N with gcd(a,N)=1
for N in range(3, 11):
    V = tuple(range(1, N)); S = safe(V, F(1, N))
    ok(f'183 N={N} isolated a/N', all(l == r and l.denominator == N for l, r in S) and len(S) == sum(1 for a in range(1, N) if gcd(a, N) == 1), str(len(S)))
# 186 lemma: x in [1/(2(N-1)),1/N) => kx in (1/N,1-1/N) for k=2..N-1
bad = 0
for N in range(3, 30):
    for x in [F(1, 2 * (N - 1)), F(1, N) - F(1, 10**6), (F(1, 2 * (N - 1)) + F(1, N)) / 2]:
        for k in range(2, N):
            if not (F(1, N) < k * x < 1 - F(1, N)): bad += 1
ok('186 multiples leave', bad == 0, f'bad={bad}')
# 187
tab = [[d(v * F(k, 6)) * 6 for v in (1, 2, 3, 5)] for k in range(1, 6)]
ok('187 table', tab == [[1, 2, 3, 1], [2, 2, 0, 2], [3, 0, 3, 3], [2, 2, 0, 2], [1, 2, 3, 1]], str(tab))
ok('187 safe 1/4', [d(v * F(1, 4)) for v in (1, 2, 3, 5)] == [F(1, 4), F(1, 2), F(1, 4), F(1, 4)])
# 189
ok('189 1/15 numerators', [d(v * F(1, 15)) * 15 for v in (2, 3, 5, 13)] == [2, 3, 5, 2])
ok('189 4/15 numerators', [d(v * F(4, 15)) * 15 for v in (2, 3, 5, 13)] == [7, 3, 5, 7])
ok('189 4≡-1 mod5, 1 mod3; lcm(5,3)=15', 4 % 5 == 4 and 4 % 3 == 1)
ok('189 min fold at 4/15 = 1/5', height((2, 3, 5, 13), F(4, 15)) == F(1, 5))
# 191
ok('191 1/3+1/5=8/15>4/15', F(1, 3) + F(1, 5) == F(8, 15) > F(4, 15))
# 192 preface G5: sum lambda >= r/3 >= 2r/(N(N-r))
ok('G5 r/3 >= 2r/(N(N-r)) N=3..60', all(F(r, 3) >= F(2 * r, N * (N - r)) for N in range(3, 61) for r in range(1, N - 1)))
# 194 rounding identity: nothing numeric. 196: bound text only.
# 198
ok('198 3/17 numerators (3,6,6,3)', [d(v * F(3, 17)) * 17 for v in (1, 2, 15, 16)] == [3, 6, 6, 3])
ok('198 6/17 numerators (6,5,5,6)', [d(v * F(6, 17)) * 17 for v in (1, 2, 15, 16)] == [6, 5, 5, 6])
W = sorted({min(v % 17, 17 - v % 17) for v in (1, 2, 15, 16)})
ok('198 W_D={1,2}', W == [1, 2])
ok('198 bound 225/16 < 17', (F(5 * 3, 2 * (5 - 2 - 1)))**2 == F(225, 16) < 17)
# local peak at 3/17: speeds 1 and 16 opposite directions
ok('198 1,16 opposite at 3/17', (F(3, 17) % 1, (16 * F(3, 17)) % 1) == (F(3, 17), F(14, 17)))
h, t = h_exact((1, 2, 15, 16)); ok('198 table solvable (h>=1/5)', h >= F(1, 5), f'h={h} at {t}')
# 2277 stress table
ok('stress V8 5/24 min 3/24', height(V8, F(5, 24)) == F(3, 24))
ok('stress V8 7/18 min 4/18', height(V8, F(7, 18)) == F(4, 18))
ok('stress V8 mod18 folds -> (2,6,7,9)', sorted({min(v % 18, 18 - v % 18) for v in V8}) == [2, 6, 7, 9])
ok('stress V8 mod24 distinct residues=7', len({min(v % 24, 24 - v % 24) for v in V8}) == 7)
f41 = sorted({min(v % 41, 41 - v % 41) for v in THIRD})
ok('stress third'' mod41 folds', f41 == [1, 7, 11, 12, 13, 15, 17, 20], str(f41))
ok('stress third'' 9/41 min 6/41', height(THIRD, F(9, 41)) == F(6, 41), str(height(THIRD, F(9, 41))))
ok('stress std6 1/6', height(range(1, 6), F(1, 6)) == F(1, 6))
# 199
ok('199 W=(1,2,3) mod 6? (1..5 fold)', sorted({min(v % 6, 6 - v % 6) for v in range(1, 6)}) == [1, 2, 3])
# 202 lemma: any D, u,v not ≡0 mod D -> some k with both >=1/5
bad = []
for D in range(2, 160):
    for u in range(1, D):
        for v in range(u, D):
            if not any(d(F(k * u, D)) >= F(1, 5) and d(F(k * v, D)) >= F(1, 5) for k in range(D)):
                bad.append((D, u, v))
ok('202 two-residue 1/5 lemma D<160', not bad, str(bad[:5]))
ok('202 count formula 2ceil(d/5)-1 <= d/2', all(2 * (-(-dd // 5)) - 1 == sum(1 for k in range(dd) if d(F(k, dd)) < F(1, 5)) and 2 * (-(-dd // 5)) - 1 <= F(dd, 2) for dd in range(2, 400)))
# 204 bounds table
def bnd(N, r): return F(1, 2) * F(N * (r + 1), 2 * (N - r - 1))**r
ok('2930 table bounds', [bnd(8, 4), bnd(12, 8), bnd(6, 3), bnd(5, 3)] == [F(80000, 81), 5509980288, 108, 500])
# 205
ok('205 2/11 (2,5,5,2)', [d(v * F(2, 11)) * 11 for v in (1, 3, 8, 10)] == [2, 5, 5, 2])
ok('205 5/11 (5,4,4,5)', [d(v * F(5, 11)) * 11 for v in (1, 3, 8, 10)] == [5, 4, 4, 5])
ok('205 W=(1,3)', sorted({min(v % 11, 11 - v % 11) for v in (1, 3, 8, 10)}) == [1, 3])
ok('205 3/44<2/15 ; 11>225/32', F(3, 44) < F(2, 15) and 11 > F(225, 32))
ok('205 3/11>4/15', F(3, 11) > F(4, 15))
print('SUMMARY chk1', sum(1 for r in R if r[1]), '/', len(R))
