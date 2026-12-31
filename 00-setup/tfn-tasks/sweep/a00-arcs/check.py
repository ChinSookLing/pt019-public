"""PT-019 SWEEP-ARCS. Two named inputs only. Python 3.9+, exact arithmetic."""
from fractions import Fraction as F
from math import gcd, isqrt, ceil
from functools import lru_cache
if not __debug__:
    raise RuntimeError("assertions required")


def units(n):
    return [i for i in range(n) if gcd(i, n) == 1]  # U_1={0}


def fold(a, d):
    return min(a % d, -a % d)


def norm(x):
    return F(fold(x.numerator, x.denominator), x.denominator)


@lru_cache(None)
def factors(n):
    f = {}
    i = 2
    while i*i <= n:
        while n % i == 0:
            f[i] = f.get(i, 0) + 1
            n //= i
        i += 1
    if n > 1:
        f[n] = 1
    return f


def divisors(n):
    ds = [1]
    for p, e in factors(n).items():
        ds += [x*p**j for x in ds for j in range(1, e+1)]
    return ds


def prime(n):
    return n > 1 and all(n % j for j in range(2, isqrt(n) + 1))


def finite_tail(U):
    # The only factor <1 in phi(n)/2^omega(n) comes from 2.
    assert U > 1
    primes = [p for p in range(2, ceil(4*U+1)) if prime(p)]

    def generate(n, cost, first):
        yield n
        for i in range(first, len(primes)):
            p = primes[i]
            z = cost * F(p-1, 2)
            if z >= U:
                break
            v = n*p
            while z < U:
                yield from generate(v, z, i+1)
                z *= p
                v *= p

    out = sorted(generate(1, F(1), 0))
    # Independent trial division through the largest recorded value.
    def ratio(n):
        a = F(1)
        for p, e in factors(n).items():
            a *= F((p-1)*p**(e-1), 2)
        return a

    assert out == [n for n in range(1, max(out)+1) if ratio(n) < U]
    return out


@lru_cache(None)
def marginal(n, c):
    if n == 1:
        return F(1)
    phi = n
    signed = [1]
    for p in factors(n):
        phi = phi // p * (p-1)
        signed += [-d*p for d in signed]
    last = ceil(c*n)-1
    count = sum(last//d if d > 0 else -(last//(-d)) for d in signed)
    return F(2*count, phi)


def capacity(K, V, c):
    return sum(marginal(K//gcd(K, v), c) for v in V)


def all_denominators(N, V, exp):
    B = max(V)
    c = F(1, N)-F(1, 4*N*B)
    tau = F(1, N-1)
    ns = finite_tail(1/(2*c-tau))
    bad = [n for n in ns if marginal(n, c) < tau]
    assert bad == list(range(2, N+1))
    for n in ns:
        u = units(n)
        assert marginal(n, c) == F(sum(fold(b, n) < n*c for b in u), len(u))
    Ks = {n*d for v in V for d in divisors(v) for n in bad if gcd(n, v//d) == 1}
    assert (len(ns), max(ns), len(Ks)) == exp
    tests = {k: capacity(k, V, c) for k in Ks}
    assert min(tests.values()) == 1
    key = 18 if N == 10 else 94
    assert all(v % key for v in V) and tests[key] == 1
    print('N', N, 'c-', c, 'tail (#,max)', len(ns), max(ns), 'exceptions 2..', N,
          'K count', len(Ks), 'min', min(tests.values()), 'equality at', key)


def example(N, V, p, K, a):
    m, B = N-1, max(V)
    t = B//m
    C = sorted(v for v in V if v != B)
    assert len(set(V)) == m == p*p and B == m*t and gcd(*V) == 1 and min(C) < t
    assert all(v % m for v in C)
    assert all(any(v % q == 0 for v in V) for q in range(2, N+1))
    high = [v for v in C if v > t and gcd(m, v) == 1]
    assert sorted(v % m for v in high) == units(m) and gcd(*high) == 1
    assert (max(C)-t)*(N*(m-p)-1) > 2*t
    slacks = []
    for v in C:
        for w in C:
            g = gcd(v, w)
            plus = g*((v+w)//(m*g)+1)
            slacks.append(B*(N*plus-v-w) - 2*v*w+v+w)
    assert min(slacks) > 0
    U = units(K)
    hits = [sum(N*fold(v*j, K) < K for v in V) for j in U]
    assert capacity(K, V, F(1, N)) == F(sum(hits), len(U))
    clean = [j for j, h in zip(U, hits) if h == 0]
    assert len(clean) == (2 if N == 10 else 6)
    assert sum(hits) == (10 if N == 10 else 48)
    rr = [fold(a*v, K) for v in V]
    if N == 10:
        assert rr == [6, 3, 5, 7, 4, 2, 2, 4, 3]
    else:
        assert min(rr) == 7 and rr[-1] == 8
    assert min(rr)*N > K
    print('N', N, 'pin min slack', min(slacks), 'K', K, 'votes', sum(hits),
          'covered', len(U)-len(clean), 'survivors', clean, 'witness', F(a, K), 'margin min', F(min(rr), K))


def exact_intersection(V, N):
    # Independent closed-interval intersections. Do not use the arcs lower bound.
    S = [(F(0), F(1))]
    for v in sorted(V):
        new = []
        for a, b in S:
            for r in range(int(a*v), int(b*v)+1):
                lo = max(a, F(r*N+1, v*N))
                hi = min(b, F((r+1)*N-1, v*N))
                if lo <= hi:
                    new.append((lo, hi))
        S = new
    assert all(b < c for (_, b), (c, _) in zip(S, S[1:]))
    return sum(a < b for a,b in S), sum(a == b for a,b in S), sum((b-a for a,b in S), F(0))


def arc_example(N, H, E, expected, lower, actual):
    Q, u, W = 23, min(H), max(H)
    sig = W-u
    assert 2*Q < N and sig >= max(Q, 2*Q-F(4*Q*Q, N))
    assert (Q+1)*(W+u) >= u*N
    J, L = 0, F(0)
    cells = []
    for q in range(1, Q+1):
        top = N*u-(u+W)*q
        n = max(0, ceil(F(top, N*sig)))
        js = units(q)
        J += 2*n*len(js)
        L += F(2*len(js)*(n*top-N*sig*n*(n-1)//2), N*u*W*q)
        for j in js:
            for r in range(n):
                a = F(r*N+q, N*u)
                b = F((r+1)*N-q, N*W)
                assert a < b
                for lo, hi in [(F(j+a, q), F(j+b, q)), (F(j-b, q), F(j-a, q))]:
                    if hi < 0:
                        lo, hi = lo+1, hi+1
                    assert 0 <= lo < hi <= 1
                    cells.append((lo,hi))
    cells.sort()
    assert all(b <= c for (_,b),(c,_) in zip(cells, cells[1:]))
    assert len(cells) == J and sum(b-a for a,b in cells) == L
    for lo, hi in cells:
        for h in H:
            k = int(h*lo)
            assert N*(h*lo-k) >= 1 and N*(k+1-h*hi) >= 1
    s = L - F(2,N)*sum(min(F(1), L+F(J,v)) for v in E)
    assert s == lower and J == expected
    if N == 50:
        assert L == F(1296090799802,12055380962625)
        assert L-F(4,50) > F(2751,100000)
        assert s > F(6088,100000)
        assert any(lo < F(1,64) < hi for lo,hi in cells)
    kbound = ceil(s*N*max(H+E)/(N-2))
    assert kbound == (1219 if N == 50 else 30)
    k, isolated, mass = exact_intersection(H+E,N)
    assert (k, isolated) == actual
    assert mass >= s and k >= kbound
    if N == 50:
        assert F(106443,10**6) < mass < F(106444,10**6)
    print('threshold 1/'+str(N), 'J', J, 'L', L, 'lower', s, 'positive at least', kbound)
    print('  independent counts positive', k, 'isolated', isolated, 'length floor (ppm)', mass*10**6//1)


def scalar_checks():
    total = F(0)
    for k in range(1, 401):
        total += F(len(units(k)), k)
        assert total >= F(k+1,2)
    for N in [8,9,10,26,49,50,55,82,126,842,1025]:
        z = sum(F(len(units(q)),q)*(1-F(3*q,N))*(1-F(3*q,2*N)) for q in range(1,N//3+1))
        assert z > F(5*N,72)
    assert F(5*55*55,144) > 2*(55-3)
    assert F(1,29) < F(5,144)
    print('scalar guards checked')



def symbolic_family(p, a):
    # Test the affine endpoints for every formal multiple t in §§3 and 7.
    # We never construct lcm(1,...,Z). No small replacement for t is assumed.
    m = p**a
    N = m+1
    D = m//p
    c0 = F(m, N*N)
    tau = F(1,N-2)
    T = max(finite_tail(1/(2*c0-tau)))
    Z = m*(m-1)*T*T
    assert Z >= max(6*m,N) and Z > N*m*m
    assert D >= 7 and F(2*(N-3),N*N) < F(5,144)
    eta = F(2,3*N)
    indices = [i for i in range(1,m) if i!=D]
    scattered = [i for i in range(1,m+1) if i not in (D,2*D)]
    assert len(scattered) == m-2 and D*2<m
    assert sorted(-i%m for i in scattered if i%p) == units(m)
    assert norm(2*eta)>F(1,N)
    for y in [F(0),F(1,N**6)]: # y=1/P in §7
        # 6*m divides t, so ceil(P/(6m)) = t/(6m)
        mx=F(1,6)+(F(1,6)+m*eta)*y
        assert 4*F(1,N)+(m-1)*eta+2*y < 1
        assert F(1,6)<=mx<F(1,5)
        assert norm(mx/p)>F(1,N)
        assert all(norm(mx+i*eta)>F(1,N) for i in scattered)
        assert N*m*(m-1)*y < F(2,N*D)
    for y in [F(0),F(1,Z)]: # y=1/t in §3
        assert F(1,N)<F(D,N)+F(2*D,m*N)*y<F(m,N)
        for kappa in [1,2]:
            assert all(F(1,N)<F(i,N)+F(2,m*N)*(kappa+i*y)<F(m,N)
                       for i in indices)
        assert all(N*(m*next_multiple-v-w) > v+w-2+(2*v*w-v-w)*y
                   for v in indices for w in indices
                   for next_multiple in [(v+w)//m+1])
        for r in range(1,D):
            h=p*r
            assert (h-F(1,N))*y/p<F(1,N)
            for j in units(m):
                i=(1-2*h)*pow(j,-1,m)%m
                assert i in indices and 0<1-F(2,N)+i*(h-F(1,N))*y<F(m,N)
    print('affine family guards N',N,'T',T,'Z',Z,'no expansion of lcm')


if __name__ == '__main__':
    ten = [3,6,10,11,13,14,16,17,81]
    H = [392+i for i in range(1,49) if i != 7]
    fifty = H+[7,19208]
    all_denominators(10,ten,(121,690,90))
    example(10,ten,3,15,2)
    all_denominators(50,fifty,(681,7140,4620))
    example(50,fifty,7,64,1)
    arc_example(49,H,[7],1100,F(8710877084621,135020266781400),(1490,56))
    arc_example(50,H,[7,19208],1118,F(8391662298476377,137833189006012500),(3664,0))
    scalar_checks()
    symbolic_family(3,4)
    symbolic_family(11,2)
