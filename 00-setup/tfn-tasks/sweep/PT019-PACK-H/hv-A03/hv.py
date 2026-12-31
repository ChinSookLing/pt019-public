from g import *
def fd(x): x=x%1; return min(x,1-x)
V=(1,5,6,7,8,13); A=tuple((v+1)//3 for v in V); print('A',A,'M',M(V),'band',Fr(1,7)<=M(V)<Fr(1,6))
print('V-2A',tuple(v-2*a for v,a in zip(V,A)),'V-A',tuple(v-a for v,a in zip(V,A)),'3V-7A',tuple(3*v-7*a for v,a in zip(V,A)))
t=Fr(22,49); print('22V mod 49',[22*v%49 for v in V],'min fold',min(fd(v*t) for v in V))
n=(0,0,0,1,0,1); b=-1; ph=[v*t+a*b-k for v,a,k in zip(V,A,n)]; print(' phases',ph,'ok',all(Fr(1,7)<=p<=Fr(6,7) for p in ph))
print(' 4/9 folds',[fd(v*Fr(4,9)) for v in V])
V=(1,7,8,15); print('(1,7,8,15) M',M(V),'13/20 folds',min(fd(v*Fr(13,20)) for v in V))
