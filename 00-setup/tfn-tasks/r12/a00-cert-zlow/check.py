#!/usr/bin/env python3
"""A00 arithmetic examples for the parity certificate and ZLow, not a Lean build."""
from itertools import combinations, product
from collections import Counter, defaultdict
from math import factorial, prod, lcm
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Use Python without -O.")


def subsets(labels):
    for n in range(len(labels)+1):
        yield from combinations(labels, n)


def rref(rows, order):
    a=[list(map(F,w)) for w in rows]
    piv=[]
    for j in order:
        k=len(piv)
        s=next((s for s in range(k,len(a)) if a[s][j]),None)
        if s is None:
            continue
        a[s],a[k]=a[k],a[s]
        a[k]=[x/a[k][j] for x in a[k]]
        for i in range(len(a)):
            if i!=k and a[i][j]:
                a[i]=[x-a[i][j]*y for x,y in zip(a[i],a[k])]
        piv.append(j)
    return tuple(piv),a[:len(piv)]


def check(V):
    d=len(V)
    indices=tuple(range(d))
    T=[e for e in product((-1,0,1),repeat=d) if sum(x*y for x,y in zip(e,V))==0]
    odd=[e for e in T if sum(e)%2]
    rank=len(rref(odd,indices)[0])
    # Find one coordinate basis with odd denominators by rational row reduction.
    # This verifies the target conditions, not Opus's Lean implementation.
    for trial in combinations(indices,rank):
        K=tuple(j for j in indices if j not in trial)
        J,U=rref(odd,trial+K)
        den=[lcm(*(a.denominator for a in row)) for row in U]
        if trial==J and all(q%2 for q in den):
            break
    else:
        raise AssertionError("no basis")
    X=[[int(a*q) for a in row] for row,q in zip(U,den)]
    L=[j for j,z in zip(J,X) if sum(z)%2]
    assert (bool(L)==bool(rank)) and len(L)<=rank and len(K)>=1
    assert all((sum(e)-sum(e[j] for j in L))%2==0 for e in odd)
    assert len({tuple(e[j] for j in J) for e in odd})==len(odd)

    # Columns in the complement basis, encoded with rational coordinates.
    A=[tuple(F(i==k)-sum(F(i==j)*z[k] for j,z in zip(J,U)) for k in K)
       for i in indices]
    assert all(any(z) for z in A)
    def trivial(e):
        return all(sum(e[i]*A[i][j] for i in indices)==0 for j in range(len(K)))
    def term(e):
        s=sum(abs(x) for x in e)
        return F((-1)**s,2**s)
    Z=sum(term(e) for e in T)
    ZH=sum(term(e) for e in T if trivial(e))
    assert Z>=ZH

    h=len(K)
    groups=[[i for i in indices if A[i][j] and not any(A[i][j+1:])] for j in range(h)]
    assert all(groups) and sum(map(len,groups))==d
    # Reinsert the forgotten coordinates in reverse order.
    coarse={():1}
    active=[]
    audits=0
    for j in reversed(range(h)):
        block=groups[j]
        m=len(block)
        steps=[A[i][j] for i in block]
        active+=block
        fibers=defaultdict(Counter)
        for S in subsets(active):
            key=tuple(sum((A[i][k] for i in S),F(0)) for k in range(j,h))
            fibers[key[1:]][key[0]]+=(-1)**len(S)
        fine={}
        for beta,table in fibers.items():
            nonzero=[x for x,b in table.items() if b]
            assert sum(table.values())==0
            # Choose m roots from the support if available, padding with zeros.
            roots=nonzero[:m]+[F(0)]*max(0,m-len(nonzero))
            lhs=sum(b*prod(x-y for y in roots) for x,b in table.items())
            rhs=(-1)**m*factorial(m)*prod(steps)*coarse.get(beta,0)
            assert lhs==rhs
            if beta in coarse:
                assert len(nonzero)>=m+1 and lhs
                audits+=1
            for x in nonzero:
                fine[(x,)+beta]=table[x]
        assert len(fine)>=(m+1)*len(coarse)
        coarse=fine
    energy=sum(b*b for b in coarse.values())
    mass=prod(len(g)+1 for g in groups)
    assert (2**d)*ZH==energy>=len(coarse)>=mass>=2**(h-1)*(rank+2)
    assert Z>=F(rank+2,2**(rank+1))
    print("V",V,"r",rank,"J",J,"L",L,"den",den,"groups",list(map(len,groups)),
          "fibers",audits,"energy",energy,"Z_H",ZH,"Z",Z,"ZLow",F(rank+2,2**(rank+1)))


for v in [(1,1),(1,2,3),(1,2,3,4,5,100),(1,-2,3,10,20,-30),(3,4,5,6,7,9),(1,2,3,4,6,18)]:
    check(v)
print("A00 parity and fiber checks OK")
