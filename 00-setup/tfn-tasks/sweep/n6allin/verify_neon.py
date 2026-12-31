# Exact check of Neon's B0-B7 branches (as stated in its reply) on all distinct primitive 5-tuples max<=40.
import itertools, math, collections
from fractions import Fraction as Fr
def ok(vs,t,N=6):
    a,d=t.numerator,t.denominator
    return all(N*min(a*v%d,d-a*v%d)>=d for v in vs)
def sub_solve(vs,N):  # exact least-denominator search, threshold 1/N
    for d in range(2,400):
        for a in range(1,d):
            if math.gcd(a,d)==1 and ok(vs,Fr(a,d),N): return Fr(a,d)
    return None
def branches(V):
    v1,v2,v3,v4,v5=V; out={}
    if v5<=5*v1: out['B0']=[Fr(1,6*v1)]
    for q in (2,3,4,5,6):
        if all(v%q for v in V): out.setdefault('B1',[]).append(Fr(1,q))
    for q,cmin in ((2,4),(3,3),(5,3)):
        D=[v//q for v in V if v%q==0]
        if len(D)>=cmin:
            y=sub_solve(D,len(D)+1); out.setdefault('B2',[]).extend([(y+j)/q for j in range(q)])
    M3=sorted(v for v in V if v%3==0); U=[v for v in V if v%3]
    if len(M3)==2:
        m1,m2=M3[0]//3,M3[1]//3
        for ur,us in itertools.combinations(U,2):
            for sg in (1,-1):
                if (ur+sg*us)%3==0 and ur+sg*us!=0:
                    A=abs(ur+sg*us)//3
                    if A>=2 and m1%A and m2%A:
                        out.setdefault('B3',[]).extend([Fr(k+j*A,3*A) for k in range(1,A) for j in range(3)])
    if len(M3) in (1,2):
        vm=M3[0]; m1=vm//3
        if len(M3)==1 or M3[1]//3<=5*m1:
            U1=[u for u in U if u%3==1];U2=[u for u in U if u%3==2]
            c=(sum(u>vm for u in U)<=1) or (all(u<=3*vm for u in U1) and all(u<=vm for u in U2)) or (all(u<=3*vm for u in U2) and all(u<=vm for u in U1))
            if c: out['B4']=[Fr(j,3)+Fr(1,6*vm) for j in (1,2)]
    M5=sorted(v for v in V if v%5==0); U5=[v for v in V if v%5]
    if len(M5) in (1,2) and v5>5*v1:
        vm=M5[0]
        if len(M5)==1 or M5[1]//5<=5*(vm//5):
            c1=len(M5)==1 and vm==v5
            c2=any(all(5*u<=(25-6*(u*j%5))*vm for u in U5) for j in (1,2,3,4))
            if c1 or c2: out['B5']=[Fr(j,5)+Fr(1,6*vm) for j in (1,2,3,4)]
    E=[v for v in V if v%2==0]; O=[v for v in V if v%2]
    if 1<=len(E)<=3:
        e1=min(E)
        if max(E)<=5*e1 and all(u<=2*e1 for u in O): out['B6']=[Fr(1,2)+Fr(1,6*e1)]
    if v5>=5*v4:
        y=sub_solve(V[:4],5); h=Fr(1,30*v4); cand=[y]
        for k in range(0,6*v5+2):
            for s in (-1,1):
                e=Fr(6*k+s,6*v5)
                if y-h<=e<=y+h: cand.append(e)
        out['B7']=cand
    return out
hits=collections.Counter(); fails=collections.Counter(); closed=0; total=0; firstopen=None; unsound=[]
for V in itertools.combinations(range(1,41),5):
    if math.gcd(*V)!=1: continue
    total+=1; br=branches(V); c=False
    for b,ts in br.items():
        good=[t for t in ts if t is not None and 0<t%1 and ok(V,t%1)]
        if good: hits[b]+=1; c=True
        else: unsound.append((V,b))
    if c: closed+=1
    elif firstopen is None: firstopen=V
print('distinct primitive tables',total,'closed by B0-B7',closed,'open',total-closed,'first open',firstopen)
print('branch hits',dict(hits)); print('branch fired but no time passed (unsound):',len(unsound),unsound[:10])
