"""Direct row-contact criterion and support of at most three rows."""
from grid import *
from itertools import combinations
def circuits(U,E):
    a=range(len(E))
    det=lambda i,j:U[i]*E[j]-U[j]*E[i]
    for i,j in combinations(a,2):
        if not det(i,j):
            assert E[i]==E[j]==0
            g=gcd(U[i],U[j])
            yield [(i,U[j]//g),(j,-U[i]//g)]
    for i,j,k in combinations(a,3):
        D=(det(j,k),det(k,i),det(i,j))
        g=gcd(*D)
        if all(D):yield [(a,b//g) for a,b in zip((i,j,k),D)]
def gate(V,n):
    A,E,U,lam,r=coordinates(V)
    for h in circuits(U,E):
        assert sum(z*E[i] for i,z in h)==sum(z*U[i] for i,z in h)==0
        L=sum(abs(z) for i,z in h)
        J=sum(max(0,-z)-z*n[i] for i,z in h)
        if len(V)*min(J,L-J)<L:return h,min(J,L-J),L
    return None

def direct(V,n,q):
    """q is one attainable integer level in the parent projection."""
    A,E,U,lam,r=coordinates(V)
    pts=reps(V,n)
    if not pts:return 'empty'
    ans='miss'
    for i,j in combinations(range(len(V)),2):
        dv=V[i]-V[j];da=A[i]-A[j]
        delta=gcd(dv,da)
        row=[da*v-dv*a for v,a in zip(V,A)]
        if min(row)<=0<=max(row):continue
        assert E[i]!=E[j] and delta==gcd(dv,E[i]-E[j]) and delta in (1,2)
        H=[(U[i]-U[j])*x+(E[i]-E[j])*z-(n[i]-n[j]) for x,z in pts]
        if min(H)<=0<=max(H):
            ans='parity'
            if (n[i]-n[j]-(U[i]-U[j])*q)%delta==0:return 'join'
    return ans

def height(V,n):
    return min(F(v*(b+1)-w*a,v+w) for v,a in zip(V,n) for w,b in zip(V,n))
def run():
    C=Counter()
    for V in narrow():
        m=len(V)
        rows=parent(V)
        high=max(height(V,n) for _,n,_ in rows)
        assert high==peak(V)[0]
        best=max(height(V,n) for _,n,status in rows if status=='join')
        C['peak missed']+=int(best<high)
        C['every component']+=int(all(c=='join' for _,_,c in rows))
        for t,n,kind in rows:
            status=direct(V,n,0)
            C[status]+=1
            assert (status=='join')==(kind=='join')
            if status!=kind: assert (kind,status)==('miss','parity')
            obstruction=gate(V,n)
            assert bool(obstruction)==(kind=='empty')
            if obstruction:
                h,J,L=obstruction
                assert m*J<L<=(m+1)*J
        # Starting with child words (no chosen mother time).
        for l,k,h,W,n,L,R,code in full_table(V):
            assert not gate(V,n)
            for q in range(ceil(L),floor(R)+1):
                status=direct(V,n,q)
                assert status in ('parity','join')
                if q%h==0:assert status=='join'
                C['child '+status]+=1
    assert (C['join'],C['empty'],C['miss'],C['parity'],C['every component'],C['peak missed'])==(796,44,168,42,84,26)
    print('independent checks',C)
    for V,n in [((1,2,3,12),(0,1,1,7)),((1,2,3,4),(0,1,1,2)),((1,5,6),(0,1,1))]:
        print('guard',V,n,'peak',peak(V)[0], 'Q=0',direct(V,n,0),'obstruction',gate(V,n),'points',reps(V,n))
if __name__=='__main__':
    run()
    # All three obstructions are relative to the *same* count vector.
    for V in [(1,3,4,7),(1,5,6),(1,2,3,4),(1,2,3,12),(3,4,7,10)]:
        print('direct',V,[(str(t),n,direct(V,n,0),str(height(V,n))) for t,n,_ in parent(V)])
