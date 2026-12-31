from fractions import Fraction as Fr
def nd(x): x=x%1; return min(x,1-x)
mn=lambda V,t:min(nd(v*t) for v in V)
# N=12 tie example
V=[v for v in range(1,12) if v!=2]+[15]; print('N12 17/36', mn(V,Fr(17,36)), nd(15*Fr(17,36)))
# N=4096 family
N=4096;m=N//2;s=m+2 if m%2==0 else m+1
s=min(x for x in range(m+1,N) if x%2==0); a=N//1024
V=set(range(1,m+1))|set(range(2*(m+1),4*m+1,2)); V.discard(2*s)
for i in range(1,a+1): V.discard(m-i); V.add(2*N-(2*i-1))
print('fam rows',len(V),'s',s,'min',mn(V,Fr(3,3*s-1)), Fr(3,3*s-1))
# table
base=(set(range(1,2049))|set(range(4098,8193,2)))
for sv,t,exp in [(2048,Fr(5,10242),Fr(2,5121)),(1,Fr(5633,5635),Fr(2,5635)),(2047,Fr(1759,6155),Fr(2,6155))]:
  V=base-{sv}; print('row',sv,len(V),mn(V,t),mn(V,t)==exp)
V=(base-{1}-{8192})|{1000000007}; print('y-replace',mn(V,Fr(5633,5635)))
