from g import *
def fd(x): x=x%1; return min(x,1-x)
# §1.1 (1,3,4,7): M=1/5; W=(1,1,2,3); u=1/4 t=2/5 b=-1
V=(1,3,4,7); A=(0,1,1,2); print('1.1 M',M(V)); print(' Vt-A at 2/5',[v*Fr(2,5)-a for v,a in zip(V,A)]); print(' W',tuple(v-2*a for v,a in zip(V,A)))
# §5.3 (1,3,4,7,25): M=5/26; witness u=2/5, b=-1, t=19/42, n=(0,0,0,1,3)
V=(1,3,4,7,25); A=tuple((v+1)//3 for v in V); W=tuple(v-2*a for v,a in zip(V,A)); print('5.3 M',M(V),'A',A,'W',W)
u=Fr(2,5); print(' child',[w*u for w in W],'floors',[floor(w*u) for w in W],'fold',min(fd(w*u) for w in W),'>=1/5')
t=Fr(19,42); n=(0,0,0,1,3); ph=[v*t+a*(-1)-k for v,a,k in zip(V,A,n)]; print(' parent 42*ph',[42*p for p in ph],'min',min(min(p,1-p) for p in ph),'>=1/6',min(min(p,1-p) for p in ph)>=Fr(1,6))
# §2.3 V=(1,5,6,7) M=1/4
print('2.3 M',M((1,5,6,7)))
# §4 (1,5,6) global peak 2/7
print('4 M(1,5,6)',M((1,5,6)))
