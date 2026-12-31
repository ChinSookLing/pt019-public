"""PT019 · A00 research example. A sufficient gate only. No full candidate scans."""
from math import gcd

def inputs(V):
    V = tuple(V)
    if not V or any(type(v) is not int or v == 0 for v in V):
        raise ValueError("A nonempty list of nonzero integer speeds is required")
    return len(V)+1, tuple(map(abs,V))

def accept(V, a, D):
    N, W = inputs(V)
    return (type(a) is int and type(D) is int and 0 < a < D
            and all(N*min((a*w)%D,(-a*w)%D) >= D for w in W))

def boundary(V, a, D):
    """Move a valid time to the left endpoint of its own safe component."""
    N, W = inputs(V)
    if not accept(V, a, D):
        raise ValueError("The time must already be certified")
    A, B, idx, k = 0, 1, None, None
    for i,w in enumerate(W):
        q = (a*w)//D
        if (N*q+1)*B > A*(N*w):
            A, B, idx, k = N*q+1, N*w, i, q
    if not accept(V,A,B):
        raise ArithmeticError("Boundary verification failed")
    return idx,k,A,B

def floor_sum(n,m,a,b):
    """sum_{j=0}^{n-1} floor((a*j+b)/m), n,a,b >= 0 and m>0."""
    ans = 0
    while True:
        qa,a = divmod(a,m)
        qb,b = divmod(b,m)
        ans += qa*(n*(n-1)//2) + qb*n
        y = a*n+b
        if y < m:
            return ans
        n,b = divmod(y,m)
        m,a = a,m

def bad(N,W,w,L,R):
    """Count violations with multiplicity in [L,R) at anchor speed w."""
    M = N*w
    n = R-L
    total = 0
    for v in W:
        a = N*v
        b = v*(N*L+1)
        total += n + floor_sum(n,M,a,b+w-1) - floor_sum(n,M,a,b+M-w)
    return total

def gate(V):
    """First successful anchor in input order. None means local MISS only."""
    N,W = inputs(V)
    for i,w in enumerate(W):
        L,R = 0,w
        if bad(N,W,w,L,R) >= w:
            continue
        while R-L>1:
            H=(L+R)//2
            if bad(N,W,w,L,H) < H-L:
                R=H
            else:
                L=H
        a,D=N*L+1,N*w
        if not accept(V,a,D):
            raise ArithmeticError("A gate invariant was violated")
        return i,L,a,D
    return None

if __name__ == '__main__':
    for V in ((2,3,4,5,6,7,9),(2,3,4,5,6,7,16)):
        print(V, gate(V))
