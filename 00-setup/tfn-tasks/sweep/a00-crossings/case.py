"""N=10^6, every input hypothesis. The long consecutive prefix is checked by residues."""
from fractions import Fraction as F
from math import gcd
from verify import params,fdist
n=10**6
r=4
R,W,K=params(n,r)
T=n-6*K
c=2*n-14*K
d=n-2
v=d*(n-1)
s0=next(i for i in range(K,2*K) if gcd(i,d)==1)
E=[v,n*v,n*v//2+d//2,v+d-s0]
assert n>=64*K and n-5<c<min(E) and len(set(E))==r
assert T<d<n-1 and v%d==0 and v%(n-1)==0
assert [d//gcd(d,w) for w in E]==[1,1,2,d]
assert min(E)==v
def trial(s,L):
    j=pow(s,-1,d)
    t=F(j,d)+F(L,n*v)
    assert K<=s<2*K and 1<=L<=1+F(K,2*n)
    # 1 .. n-5 all strictly safe. Only u=d-s can have residue d-1.
    assert n-5<d and (n-5)*L<v
    assert 1<=d-s<=n-5 and d*(d-s)*L<(n-d)*v
    bad=[i for i,w in enumerate(E) if fdist(w*t)<=F(1,n)]
    print("s",s,"lambda",L,"j",j,"t",t,"weak misses",bad)
    return bad
print("C = [1, n-5], n",n,"R W K T cap",R,W,K,T,c,"E",E)
assert trial(s0,F(1))==[0,1,2,3]
assert trial(s0,1+F(3,n))==[3]
s1=next(i for i in range(s0+1,2*K) if gcd(i,d)==1)
assert not trial(s1,1+F(3,n))
print("TEST OK")
