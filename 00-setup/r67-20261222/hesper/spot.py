from fractions import Fraction as F
def marg(t,vs):
    N=len(vs)+1; a,D=t.numerator,t.denominator
    return [N*min((a*v)%D,(-a*v)%D)-D for v in vs]
core=[1,2,3,5,6,7,8,9,10]
print('s6', marg(F(7,30),core))
v14=[101*x for x in core]+[17,44,83,233]
print('8.2', min(marg(F(97,3030),v14)), len(v14))
v=[78,247,314,520,702,1001,1053,1261,2210]
print('8.3', marg(F(11,2470),v))
w=[154,203,443,496,801,1050,1160,1760,1770]
print('9 5/12', min(marg(F(5,12),w)), '10:',min(marg(F(1311,1540),w)))
c=[351,520,553,620,804,1280,1629,1677,1694]
print('CE 2/15', marg(F(2,15),c))
# no 3-AP with signs in 8.3
s=set(v)|{-x for x in v}
print('3AP', any((a+b)%2==0 and (a+b)//2 in s and a!=b and (a+b)//2 not in (a,b) for a in s for b in s))
print('div', all(any(x%D==0 for x in v) for D in range(2,11)))
# optimality example L=3..8: brute first X in [1,C_L] fine grid
for L in range(3,9):
    N=3*L+1; vs=[i for i in range(1,N+1) if i!=L+1]
    C=F(2*N+1,2*L+3)
    ok=lambda X: all(min((X*x/N)%1,1-(X*x/N)%1)>=F(1,N) for x in vs)
    grid=[F(j,2000*(2*L+3)) for j in range(2000*(2*L+3),int(C*2000*(2*L+3)))]
    print(L, ok(C), any(ok(X) for X in grid[::7]))
