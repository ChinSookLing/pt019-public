from fractions import Fraction as F
from math import lcm, gcd
from functools import reduce
def d3(vs,t):
    a,d=t.numerator,t.denominator;N=len(vs)+1
    if not 0<a<d: return False,None
    m=[N*min(a*v%d,d-a*v%d)-d for v in vs]; return all(x>=0 for x in m), min(m)
Lc=lambda n: reduce(lcm,range(1,n+1))
L7=Lc(56); L9=Lc(18); L72=Lc(72)
T7=[L7,2*L7,3*L7+10,4*L7+2,7*L7+2,7*L7+5]
claims={
 'Neon N9 t=1/5+1/(9L)':([12252240,24504480,36756722,61261201,73513443,85765684,98017923,110270162],F(22054033,110270160)),
 'Neon N7 alt t=1/(5L)':(T7,F(1,5*L7)),
 'GLM N9 L=lcm(1..72) t=1/3-8/(9L)':([L72,2*L72,3*L72+10,4*L72+3,5*L72+7,7*L72+2,9*L72+5,9*L72+11],F(1,3)-F(8,9*L72)),
 'DeepSeek N7 cL c=1..6 t=1/3-20/(7L)':([c*L7 for c in range(1,7)],F(1,3)-F(20,7*L7)),
 'Qwen N5 (3,4,5,6) t=1/11':([3,4,5,6],F(1,11)),
}
print('L9 check',L9, 'Neon a/d', F(1,5)+F(1,9*L9)==F(22054033,110270160))
for k,(V,t) in claims.items():
    ok,m=d3(V,t); print(k,'| gcd',reduce(gcd,V),'| D3',ok,'| min margin',m)
print('--- scan t=j/(kL), k<=12, j<k*? small j<=3 ---')
L8=Lc(64); T8=[L8,L8+23,2*L8,2*L8+16,4*L8+25,5*L8+17,7*L8+16]
for name,T,L in (('N7',T7,L7),('N8',T8,L8)):
    hits=[(j,k) for k in range(1,17) for j in range(1,4) if d3(T,F(j,k*L))[0]]
    print(name,hits[:10])
L20=Lc(20); V=[L20,2*L20+6,3*L20-4,4*L20-10]
print('Kimi N5', d3(V,F(1,2)-F(3,5*L20)), 'gcd',reduce(gcd,V), 'near-zero hits',[(j,k) for k in range(1,11) for j in (1,2) if d3(V,F(j,k*L20))[0]][:4])
print('GLM N9 near-zero', [(j,k) for k in range(1,19) for j in (1,2,3) if d3([L72,2*L72,3*L72+10,4*L72+3,5*L72+7,7*L72+2,9*L72+5,9*L72+11],F(j,k*L72))[0]][:4])
print('Neon N9 near-zero', [(j,k) for k in range(1,19) for j in (1,2,3) if d3(claims['Neon N9 t=1/5+1/(9L)'][0],F(j,k*L9))[0]][:4])
