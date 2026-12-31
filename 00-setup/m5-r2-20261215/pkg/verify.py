"""Small exhaustive oracles are confined to this audit program."""
from random import Random
from collections import Counter
from itertools import combinations
from round2 import pair,decide,gate2,windows,bad,gate5
from pair import stats

def invalid(N,w,v,k):
    return not w <= (N*k+1)*v%(N*w) <= (N-1)*w

def check_pair(N,w,u,v,L,R):
    got=pair(N,w,u,v,L,R)
    hits=[i for i in range(L,R) if invalid(N,w,u,i) and invalid(N,w,v,i)]
    assert (got in hits if hits else got is None),(N,w,u,v,L,R,got,hits)
    return int(bool(hits))

def check_window(N,U,w,L,R,C):
    counts=[sum(invalid(N,w,v,k) for v in U) for k in range(L,R)]
    E=sum(counts)-len(counts)
    tr=[]
    kind,x=decide(N,U,w,L,R,tr)
    assert tr[0][-1]==E
    seen=set()
    for _,p,J,balance in tr[1:]:
        assert p not in seen and L<=p<R
        seen.add(p)
        assert counts[p-L]==len(J)>=2
        assert balance==E-sum(counts[i-L]-1 for i in seen)
    assert len(seen)<=max(E+1,0)
    if E>(R-L).bit_length()-1:
        assert kind=='skip'
    elif 0 in counts:
        assert kind=='hit' and L<=x<R and not counts[x-L]
    else:assert kind=='empty' and x is None
    C[('negative' if E<0 else 'zero' if E==0 else 'positive',kind)]+=1

def run():
    r=Random(301)
    count=0
    for _ in range(3000):
        N=r.randrange(2,25);w=r.randrange(1,150);L=r.randrange(w);R=r.randrange(L+1,w+1)
        u=r.randrange(1,10000);v=r.randrange(1,10000)
        count+=check_pair(N,w,u,v,L,R)
    print('pair random',3000,'nonempty',count)
    count=0;hits=0
    for N in range(2,7):
        for w in range(1,7):
            for u,v in combinations(range(1,7),2):
                for L in range(w):
                    for R in range(L+1,w+1):
                        hits+=check_pair(N,w,u,v,L,R);count+=1
    print('pair grid',count,'nonempty',hits)
    C=Counter()
    for _ in range(3000):
        N=r.randrange(3,10)
        U=sorted(r.sample(range(1,61),N-1))
        w=r.choice(U);L=r.randrange(w);R=r.randrange(L+1,w+1)
        check_window(N,U,w,L,R,C)
    print('windows',sum(C.values()),sorted(C.items()))
    for bits in (64,512,2048):
        s=2**bits
        w=14*s
        k=pair(7,w,4,5,1,5*s+1)
        assert k is not None and 1<=k<=5*s and invalid(7,w,4,k) and invalid(7,w,5,k)
        assert pair(7,w,1,2,3*s,4*s) is None
    print('large pairs',6)
    V=(2,3,4,5,6,14)
    assert gate5(V) is None
    for l,h in [(1,6),(8,13),(1,13),(0,14)]:
        tr=[];out=decide(7,V,14,l,h,tr)
        print('case',tr,out)
    assert gate2(V)==(8,98,14,1,'overlap')
    assert gate2(tuple(-3*x for x in V))==(8,294,14,1,'overlap')
    V=(35,134,144,182,216,230)
    a=gate2(V)
    assert a[-1]=='choice'
    gaps=[]
    for w,l,h in windows(7,V):
        E=sum(invalid(7,w,v,k) for v in V for k in range(l,h))-(h-l)
        assert E==bad(7,V,w,l,h)-(h-l)
        gaps.append(E-((h-l).bit_length()-1))
    assert min(gaps)>0
    print('outside guarantee',V,len(gaps),'minimum E minus cap',min(gaps),a)
    print('call stats',stats)
if __name__=='__main__':run()
