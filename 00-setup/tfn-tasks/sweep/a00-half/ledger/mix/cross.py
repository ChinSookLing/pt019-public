"""Independent spot checks of the interval counts and local path bound."""
from math import gcd, isqrt
from bisect import bisect_right
from medium import sieve, Index, prepare, worst, BIG, runs, START
from large import L,P,patterns,R,EXTRA

def plain(l,r,phi):
    # Literal intervals in s, with no prefix caches.
    A=[];B=[];C=[];D=0
    for s in range(2,2*r+1,2):
        j=s//2
        p=phi[j]
        if 2*s<=r:
            w=7 if 7*s>2*l and 3*s<=r else 6
            c=-((-1000*p)//(w*j))
            if s%4==2:A.append(c)
            elif s%8==4 or (3*s<=r and not
                  (12*s>r and 6*s<=l or 48*s>r and 24*s<=l)): B.append(c)
        if 2*s>l and 3*s<=2*r:
            c=-((-1000*p)//r)
            if s%4==2:A.append(c)
            elif s%8==4:B.append(c)
        if 3*s>2*l and 6*s<=5*r:C.append(-((-1000*p)//r))
        if 6*s>5*l and s<=r and 5*p<=r:D+=1
        if s>l and 5*p<=2*r:D+=1
    A.sort();B.sort();C.sort()
    values=[]
    x=None
    for y in (90,100,105,110,112,115,120,125,130,135,140,143,145,
              150,155,160,165,166,168,170,175,180,185,190,195,200):
        use_hi=0 if x is None else x*l//1000+1
        use_all=l//8+1-bisect_right(A,y) if y<=130 else 0
        values.append(bisect_right(B,y)+bisect_right(C,y)+D-max(use_hi,use_all))
        x=y
    return max(values)

def check_ends():
    stages=list(runs(START,BIG-1))
    selected=stages[:8]+stages[9::47]+stages[-1:]+[(1023,1024),(1024,1024),(2047,2050)]
    phi=sieve(BIG)
    for j in [1,2,3,5,6,9,31,60,64,89,128,255,512,1024,1381,4095,10001]:
        assert sum(gcd(a,2*j)==1 for a in range(1,2*j))==phi[j]
    idx=Index(phi)
    snap=prepare(phi,selected)
    for l,r in selected:
        assert plain(l,r,phi)==worst(l,r,snap,idx)
    print('plain interval vs indexed',len(selected),'including last',stages[-1])

def path_check():
    # Minimum weight of a binary path with the three local restrictions.
    count=0
    for N in [4,5,10,11,12,40,41,72,96,127,180,247,300]:
        for s in range(2,N//2+1,2):
            total=0
            units=[a for a in range(1,s) if gcd(a,s)==1]
            for b in range(N-s//2+1,N+s//2+1):
                if gcd(b,s)!=1:continue
                prev={():0}
                for u in range(b,2*N+1,s):
                    nxt={}
                    for seq,old in prev.items():
                        for d in (0,1):
                            if seq and seq[-1]+d==0:
                                if (len(seq)==1 or 2*u-s<3*N or u+s>2*N
                                    or seq[-2]==0): continue
                            key=(*seq,d)[-2:]
                            nxt[key]=min(old+d,nxt.get(key,10**8))
                    prev=nxt
                total+=min(prev.values())
                count+=1
            rough=sum(1 for d in range(1,s+1) if s%d==0 and
                      all(d%(j*j) for j in range(2,isqrt(d)+1)))
            assert 5*s*(total+rough)>=2*N*len(units)
    print('binary paths',count,'checks OK')

if __name__=='__main__':
    assert sum(d for d,u,e,g in patterns)==1
    assert sum(e for d,u,e,g in patterns)==3**len(P)
    assert L==BIG and R==EXTRA[-1]
    check_ends()
    path_check()
