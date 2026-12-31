"""Exact, input-free checks for R61-E. No velocity instances, no sample scan."""
from itertools import chain
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
base=Path(__file__).resolve().parent
refs={
 'PLAN.md':'c4c0f6f6fc4e0e6a7f76a0b38786848ff6d06c5da63c64584053f4a84ecb226d',
 'R58-E.md':'af4e52dc92e72a5c013c826944a56de1956ad25b7b0c30f7c09ed55f8aab4de6',
 'R60-PLAN.md':'9c2362ea50c675dc5a81516ef593439b831d360aba03388f9a5f0b5dd6401b1c',
 'R60-E-final.md':'503259e4b6a47cbca51e9439bd2ee324ce048ce6794ee12c9d123ed1f4b7cc7e'
}
for name,h in sorted(refs.items()):
    assert sha256((base/'ref'/name).read_bytes()).hexdigest()==h
print('TEST references SHA256 4/4')
src=base/'witness61.py'
compile(src.read_bytes(),src.name,'exec')
print('TEST witness61.py syntax only, generated speed lists = 0')

# All offsets below are formal integers before reduction by an arbitrary q>=12.
def partners(offsets,anchor):
    return tuple(d-anchor for d in offsets if d!=anchor)
T=(0,1,3)
pairs=[partners(T,d) for d in T]+[partners((0,4,8),0)]
assert pairs==[(1,3),(-1,2),(-3,-2),(4,8)]
whole=[0,*chain.from_iterable(pairs)]
assert len(set(whole))==9 and max(whole)-min(whole)==11
print('TEST offsets',pairs,'span 11 < q')

# Positive x=1/N. Evaluate after division by x or x^2 where indicated.
# All adverse coefficients attain their adverse bound at x=1/13.
X=F(1,13)
sg,et,ga=F(1,512),F(1,128),F(63,64)
assert F(1,4)>F(1,5)
assert 2*sg<et
assert F(3,1024)<1
assert F(1,4)-F(3,1024)*X**2>2*X
assert F(1,4)>X/2 and F(6,8)>F(1,2)
assert F(2,1024**3)*X**4<sg
assert F(3,2048)<sg
assert F(1,12)-et*X>X
assert ga+et==F(127,128)<1
assert F(1,3)+(ga+et)*X<F(1,2)
assert F(1,6)-et*X>X/(1-2*X)
child=ga-et+F(1,6)
center=ga-et+F(1,4)
assert child==F(439,384)>1/(1-X)
assert center==F(157,128)>1/(1-2*X)
assert X/(1-X)<F(1,6)
assert (1-X**3/1024)/2>X
print('TEST bounds valid on 0 < 1/N <= 1/13 by coefficient monotonicity')
print('TEST adjacent bad upper coefficient',ga+et,'< 1')
print('TEST b margin at adverse bound',F(1,12)-(1+et)*X,'> 0')
print('TEST child lower coefficient',child,'>',1/(1-X))
print('TEST centered lower coefficient',center,'>',1/(1-2*X))
print('TEST h lower bound 1/6 >',X/(1-X))

# Formal multivariate polynomials over the rationals, standard library only.
class Poly(dict):
    def __add__(self,other):
        c=Poly(self)
        for key,t in poly(other).items():
            c[key]=c.get(key,F(0))+t
            if not c[key]:
                del c[key]
        return c
    __radd__=__add__
    def __neg__(self):
        return Poly({k:-v for k,v in self.items()})
    def __sub__(self,other):
        return self+(-poly(other))
    def __rsub__(self,other):
        return poly(other)+(-self)
    def __mul__(self,other):
        c=Poly()
        for key,x in self.items():
            for key2,y in poly(other).items():
                c+=Poly({tuple(sorted(key+key2)):x*y})
        return c
    __rmul__=__mul__
    def __truediv__(self,constant):
        return self*F(1,constant)

def poly(x):
    if isinstance(x,Poly):
        return x
    return Poly({():F(x)}) if x else Poly()

def variables(names):
    return [Poly({(n,):F(1)}) for n in names.split()]

r,s,b,p,m,n,j,D,L,lam,g,B=variables('r s b p m n j D L lam gamma B')
P=r*p-D*m
Q=s*(p+L)-D*n
A=s*P-r*Q+L*r*s
assert A==D*(r*n-s*m)
assert s*(P+r*lam-B)+r*(s*(L-lam)-Q-B)==A-B*(r+s)
T=b*(p+1)-D*j
assert b*(P+r)-r*T==D*(r*j-b*m)
assert b*(s*(p+2)-D*n-s)-s*T==D*(s*j-b*n)
assert r*p-D*m-(r*(p+2)-D*n)+2*r==D*(n-m)
print('TEST (A), budget, (B) both sides and r=s, L=2')

ai,aj,ri,rj,scale,h,eps,delta=variables('Ai Aj Ri Rj scale l eps delta')
assert aj*(ai*scale+ri)-ai*(aj*scale+rj)==aj*ri-ai*rj
assert (ai+eps)*2*h-ai*(2*h+delta)==2*h*eps-ai*delta
print('TEST common divisor determinant and difference perturbation')

# Digit identity for J*x0 and J^2*x0, after clearing powers of J.
J,a0,a1,a2=variables('J a0 a1 a2')
num=a0*J*J+a1*J+a2
assert J*num-a0*J*J*J==J*(a1*J+a2)
assert J*J*num-(a0*J+a1)*J*J*J==a2*J*J
alpha=variables('alpha')[0]
assert (g+alpha/2)+(lam-F(1,2))*alpha==g+lam*alpha
assert (-g-alpha/2)+(lam-F(1,2))*alpha==-g-(1-lam)*alpha
assert (g+alpha/2)-alpha/2==g
assert (-g-alpha/2)+alpha/2==-g
print('TEST digit shifts and both endpoint signs')

R,X0,a,rho,k,p1,p2,z,e1,e2,total=variables('R X a rho k p1 p2 z e1 e2 total')
# a is the integer part removed by taking a fractional part.
assert 3*((1+R-a)/3)==R+(1-a)
assert X0+2*((F(1,2)+(R-X0-F(1,2)-a))/2)==R-a
# After summing, third center error has sign opposite the first two.
p3=n-p1-p2+D*k
assert z*(p1+p2+p3+F(3,2))==z*(n+F(3,2))+z*D*k
assert (total-(X0+e1)-(R+e2))-(total-X0-R)==-e1-e2
assert (n-1)+3*((1+rho)/3)==n+rho
# Endpoints of affine images of [0,1], hence also [0,1).
for x in (F(0),F(1)):
    assert F(1,3)<=(1+x)/3<=F(2,3)
    assert F(1,4)<=(F(1,2)+x)/2<=F(3,4)
print('TEST three-center sum, common numerator, error cancellation, common lambda')
print('TEST exact identities only. No new samples, child windows or h trials.')
