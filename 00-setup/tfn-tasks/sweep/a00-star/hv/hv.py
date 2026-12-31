from g import *
def fold_(x): x=x%1; return min(x,1-x)
# §3.2
V=(3,4,7,11,15,18); A=(0,0,0,1,1,1); W=tuple(v-8*a for v,a in zip(V,A)); print('3.2 W',W,'M(V)',M(V))
u=Fr(1,13); t=Fr(1,21); print(' child folds',[fold_(w*u) for w in W],'min>=1/6',min(fold_(w*u) for w in W)>=Fr(1,6))
print(' parent folds',[fold_(v*t) for v in V],'min',min(fold_(v*t) for v in V),'>=1/7',min(fold_(v*t) for v in V)>=Fr(1,7))
print(' n',[floor(w*u) for w in W])
# §5
V=(3,4,7,10); print('5 M',M(V),'=4/17',M(V)==Fr(4,17)); t=Fr(3,17); print(' A',[round(v*t) for v in V],'17e',[17*(v*t-round(v*t)) for v in V])
W=(3,4,7,7); print(' direct child',[fold_(w*Fr(1,12)) for w in W],'parent',[fold_(v*Fr(1,15)) for v in V])
# §2.2
V=(1,2,3,4,5,6,7); print('2.2 M',M(V))
