"""Compare projected interval bounds, all under the original rounding direction."""
from cells import *

def compare():
    allrows=Counter()
    tot=Counter()
    seen=False
    for V in narrow():
        A,E,U,lam,r=coordinates(V)
        N=len(V)+1
        seenrow=Counter()
        delta=F(lam,N*(N-1))
        sharp=delta/(3*rad(V,A))
        assert sharp>=delta
        for l,k,h,W,n,L,R,code in full_table(V):
            pts=reps(V,n)
            line=sorted(F(lam*k-r*l)*u for u in comp_peak(W,n)[:2])
            plain=sorted(lam*z-r*x for x,z in pts)
            a,b=plain[0],plain[-1]
            assert L<=a-sharp<=a<=line[0]<=line[1]<=b<=b+sharp<=R
            seenrow.update({'pt':int(2*delta>=h),'line':int(line[1]-line[0]+2*delta>=h),
              'plane':int(b-a+2*delta>=h),'loose-hit':int(hits(a-delta,b+delta,h)!=None),
              'sharp':int(b-a+2*sharp>=h),'sharp-hit':int(hits(a-sharp,b+sharp,h)!=None),
              'exact':int(code=='1'),'all':1})
            if V==(1,2,6) and n==(0,0,1):
                print('Example',V,W,n, 'h',h,'line',line,'plane',sorted(pts),'image',plain,'expansion',delta,sharp,'J',L,R)
                assert b-a+2*delta==h and line[1]-line[0]+2*delta<h
                seen=True
        tot.update(seenrow)
        allrows.update({x:int(t>0) for x,t in seenrow.items()})
    print('by record',tot)
    print('by V',allrows)
    assert seen and tot['all']==1178 and allrows['all']==152
if __name__=='__main__':compare()
