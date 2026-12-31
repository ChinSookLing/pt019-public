from fractions import Fraction as F
from math import floor,lcm
def ok(V,t):
    N=len(V)+1
    return all(N*min((t*v)%1,1-(t*v)%1)>=1 for v in V)
def d3(V,t):
    N=len(V)+1; D=t.denominator; a=t.numerator
    return [N*min(a*v%D,D-a*v%D)-D for v in V]
X=(1,2,3,4,5,7,24);V8=(2,6,7,9,12,16,20);V9=(2,12,15,16,17,18,19,28)
print('X 9/56',ok(X,F(9,56)),d3(X,F(9,56)))
print('V8 17/72',ok(V8,F(17,72)));print('V9 5/54',ok(V9,F(5,54)))
print('(1,11,12) 19/48',ok((1,11,12),F(19,48)))
# X no safe point denominators 2..16
print('X none q<=16',not any(ok(X,F(a,q)) for q in range(2,17) for a in range(1,q)))
# V8 pair eq
print('V8 32=160i+128c+288d sol',[(i,c,d) for i in range(1) for c in range(1) for d in range(1) if 160*i+128*c+288*d==32])
B=lcm(*range(1,19));W=(1,2*B,12*B,16*B,17*B,18*B,19*B,28*B)
t=F(1,2)+F(1,5*B);print('B',B,'t',t,ok(W,t))
print('W no grid q<=18',not any(ok(W,F(a,q)) for q in range(2,19) for a in range(1,q)))
# (1,3,4,7) true NO? check denominators up to bound
V=(1,3,4,7);print('(1,3,4,7) any rational q<=4*lcm',any(ok(V,F(a,q)) for q in range(2,4*84*2+1) for a in range(1,q)))
for N in (8,10,12,14):
    Vf=tuple(list(range(1,N-2))+[N-1,N*(N-2)//2]);
    print(N,len(Vf)==N-1,'y=1/(N-2) others ok', all((N-1)*min((F(1,N-2)*v)%1,1-(F(1,N-2)*v)%1)>=1 for v in Vf[:-1]), 'M',Vf[-1],(N-1)**2//2, 'solvable q<=600',any(ok(Vf,F(a,q)) for q in range(2,300) for a in range(1,q)))
