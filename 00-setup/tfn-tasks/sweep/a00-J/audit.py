"""PT-019 J. Exact interval checks. Uses only the Python standard library."""
from fractions import Fraction as F
from math import floor,ceil,gcd
from itertools import combinations
from pathlib import Path
from hashlib import sha256
import re

root=Path(__file__).resolve().parent
def source_audit():
    for tag,orig in [('TAIL','29a86aba9e7e983e6b13fb53cb2e24ed80844f57049f124c99c27330acadfb76'),('I','1f60d43feeadf408cb73ade88e94a2e937380642c786f6b2f924122eba331ebd')]:
        path=root/(tag+'-fixed')/('PT019-SWEEP-'+tag+'-A00.md')
        lines=path.read_text().splitlines(keepends=True)
        patch=(root/(tag+'.diff')).read_text().splitlines(keepends=True)
        edits=[]
        i=2
        while i<len(patch):
            start=int(re.search(r'\+(\d+)',patch[i]).group(1))-1
            old=[];new=[]
            i+=1
            while i<len(patch) and not patch[i].startswith('@@'):
                if patch[i][0] in ' -':old.append(patch[i][1:])
                if patch[i][0] in ' +':new.append(patch[i][1:])
                i+=1
            edits.append((start,new,old))
        for start,new,old in reversed(edits):
            assert lines[start:start+len(new)]==new
            lines[start:start+len(new)]=old
        assert sha256(''.join(lines).encode()).hexdigest()==orig
        print('recovered source',tag,orig)
def folded(x):return min(x%1,(-x)%1)
def exact_volume(n,h,w,L):
    if L==0:return w
    a=2/(n*L)
    return a*(1-max(0,1-F(w)/a)**(h+1))/(h+1)
def numbers():
    for n,w in [(10,1000),(9,729)]:
        LL=F(2*2,(10-4)*w)*F(1500,1501)
        assert 6*w==3*n**3*2 and LL< F(4,6*w)
        val=exact_volume(n,2,w,LL)
        assert val>n**2 and (n!=10 or val==F(1501,15))
        print('TAIL n,w,L,I,n^2',n,w,LL,val,n**2)
    L=F(1,40);z=F(191,500)
    assert 14<15 and L<F(2,75) and exact_volume(7,1,15,L)==F(40,7)
    print('old threshold example',min((folded(d*z)+d*L/2,d) for d in range(1,15)))
    assert all(folded(d*z)+d*L/2>=F(1,7) for d in range(1,15))
    assert min(q for q in range(2,210) if gcd(q,210)==1)==11
def cells(V,z):
    rows=[(F(0),F(1),())]
    for v in V:
        new=[]
        for l,r,p in rows:
            for k in range(ceil(v*l-1+z),floor(v*r-z)+1):
                a=max(l,(k+z)/v); b=min(r,(k+1-z)/v)
                if a<=b:new.append((a,b,(*p,k)))
        rows=new
    return rows
def spans(V,z):return [(l,r) for l,r,p in cells(V,z)]
def verify_hole():
    C=(1,3,4,5)
    assert spans(C,F(1,5))==[(F(11,25),F(9,20)),(F(11,20),F(14,25))]
    pset={p for l,r,p in cells(C,F(1,5))}
    old=[(l,r) for l,r,p in cells(C,F(1,6)) if p in pset]
    assert old==[(F(13,30),F(11,24)),(F(13,24),F(17,30))]
    assert max(max(abs(9*l-k),abs(9*r-k)) for (l,r),k in zip(old,[4,5]))==F(1,8)
    V=C+(9,)
    assert spans(V,F(1,6))==[(x,x) for x in (F(1,6),F(5,6))]
    print('I exception N=6 old',old,'all',spans(V,F(1,6)))
    V=(*range(1,30),31,90)
    assert spans(V,F(1,32))==[(F(j,32),F(j,32)) for j in range(1,32,2)]
    print('I N=32 B=90 whole circle, 16 singletons')
def dirs(V):
    D={F(0),F(1)}
    for v in V:D.update(F(2*a+1,2*v) for a in range(v))
    D=sorted(D)
    for x,y in zip(D,D[1:]):
        A=tuple(floor(v*(x+y)/2+F(1,2)) for v in V)
        if any(A[i]*V[0]!=A[0]*V[i] for i in range(1,len(V))):yield A
def merges(V,A):
    M={}
    for i,j in combinations(range(len(V)),2):
        z=V[j]-V[i]; f=A[j]-A[i]; g=gcd(z,f)
        for s in (-1,1):
            c,d=s*f//g,-s*z//g
            W=tuple(c*v+d*a for v,a in zip(V,A))
            if min(W)>0:M[c,d]=W
    return M
def refute_R():
    V=(1,5,6,7,8,11,13,19,54);A=tuple((v+1)//3 for v in V)
    assert spans(V,F(8,73))==[(x,x) for x in (F(35,73),F(38,73))]
    M=merges(V,A);sums={(1,-2):10,(1,-1):8,(3,-7):8}
    assert M.keys()==sums.keys()
    for cd in sorted(M):
        W=M[cd]
        J=cells(W,F(1,9))
        assert len(J)==sums[cd]
        total=0
        for l,r,p in J:
            # v_1=1, A_1=0 fixes t in [p_1+theta,p_1+1-theta].
            theta=F(1,10)
            low=p[0]+theta;high=p[0]+1-theta
            for b in range(ceil((p[1]+theta-5*high)/2),floor((p[1]+1-theta-5*low)/2)+1):
                total+=1
                assert max((k+theta-b*a)/v for v,k,a in zip(V,p,A))>min((k+1-theta-b*a)/v for v,k,a in zip(V,p,A))
        print('R',cd,'components',len(J),'individual integer b checked',total,'hits 0')
    for v,a in zip(V,(0,)*8+(1,)):
        w=v-53*a; p=floor(w*F(2,9))
        assert F(1,9)<=w*F(2,9)-p<=F(8,9) and F(1,10)<=v*F(11,50)-11*a-p<=F(9,10)
def intersect(I,J):
    return [(max(l,s),min(r,t)) for l,r in I for s,t in J if max(l,s)<=min(r,t)]
def child(V,A,a):
    # Only the child variable u is used to build these intervals.
    N=len(V)+1; beta=F(1,N-1)
    W=tuple(v-a*b for v,b in zip(V,A))
    if min(W)<1 or len(set(W))==len(W):return []
    I=[(F(0),F(1))]
    for w,b in zip(W,A):
        # Negative residual w*u-b.
        J=[((b-1+beta)/w,min((b-beta)/w,F(N*b-1,N*w+a)))]
        if N*w>a:  # Positive residual w*u-b.
            J.append((max((b+beta)/w,F(N*b+1,N*w-a)),(b+1-beta)/w))
        I=intersect(I,J)
        if not I:break
    for l,r in I:
        for u in {l,r}:
            t=u/(1+a*u)
            for v,w,b in zip(V,W,A):
                p=floor(w*u)
                assert beta<=w*u-p<=1-beta and F(1,N)<=v*t-p<=1-F(1,N)
                assert abs(w*u-b)>0 and t<1
    return I
def pick(V):
    for A in dirs(V):
        for a in sorted({j-i for i,j in combinations(V,2)}):
            R=child(V,A,a)
            if R:
                u=R[0][0]; t=u/(1+a*u)
                return A,a,u,t
    raise ValueError(V)
def targeted():
    text=(root/'I-fixed/back.txt').read_text()
    VV=[tuple(map(int,re.findall(r'\d+',s.split(' H,')[0]))) for s in text.splitlines() if s.startswith('V (')]
    assert len(VV)==len(set(VV))==7
    for i,V in enumerate(VV,1):
        A,a,u,t=pick(V)
        assert not child(V,[(v+1)//3 for v in V],1)
        W=tuple(v-a*y for v,y in zip(V,A))
        U,D=u.numerator,u.denominator
        res=tuple(w*U-y*D for w,y in zip(W,A))
        assert all(v*U-y*(D+a*U)==r for v,y,r in zip(V,A,res))
        assert all(D<=len(V)*abs(r)<=(len(V)-1)*D and (len(V)+1)*abs(r)>=D+a*U for r in res)
        print(i,V,'A',A,'a',a,'u',u,'t',t,'residual',res,'P3 restricted False')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('do not use -O')
    source_audit();numbers();verify_hole();refute_R();targeted()
