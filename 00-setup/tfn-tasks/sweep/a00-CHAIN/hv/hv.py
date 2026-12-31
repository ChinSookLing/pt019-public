from fractions import Fraction as F
from math import floor
def maxsol(word,N):
    # word: list of (row,k); greedy relaxation of upper bounds (§2); returns dict or None(=reaches zero)
    edges=[(word[t],word[t+1]) for t in range(len(word)-1)]
    U={word[-1][0]:2*word[-1][1]}
    changed=True
    while changed:
        changed=False
        for (i,k),(j,l) in edges:
            if j in U:
                A=N*l-1;B=N*k+1
                new=(B*U[j]-1)//A
                if new<=0: return None
                if i not in U or new<U[i]: U[i]=new; changed=True
    return U
# §6 N=4 example
w=[('c',0)]+[(r,k) for k in range(1,7) for r in 'abc']
print('§6 N=4 word ->', maxsol(w,4))
# check speeds (14,13,12) cover? min fold at 1/26 claimed 6/13
sp={'a':14,'b':13,'c':12}; t=F(1,26); print(' fold at 1/26', min(min((v*t)%1,1-(v*t)%1) for v in sp.values()))
# §5 Farey rigidity: half Farey of order N with each position its own row -> maxsol equals denominators
def farey(N):
    a,b,c,d=0,1,1,N; out=[(0,1)]
    while c/d<=0.5:
        out.append((c,d)); k=(N+b)//d; a,b,c,d=c,d,k*c-a,k*d-b
    return out
for N in (5,7,9,12):
    fs=farey(N); word=[(idx,num) for idx,(num,den) in enumerate(fs)]
    U=maxsol(word,N); ok=U is not None and all(U[idx]==den for idx,(num,den) in enumerate(fs))
    # also (1) holds with denominators
    holds=all((N*fs[t+1][0]-1)*fs[t][1] < (N*fs[t][0]+1)*fs[t+1][1] for t in range(len(fs)-1))
    print('§5 N',N,'positions',len(fs),'max solution = denominators',ok,'(1) strict',holds, 'last', fs[-1])
# §8 family N=7: safe time t=1/2+1/((N-1)L)
from math import lcm
from functools import reduce
for N in (5,6,7):
    L=reduce(lcm,range(1,N+1)); V=[1]+[N**i*L for i in range(N-2)]
    t=F(1,2)+F(1,(N-1)*L); print('§8 N',N,'rows',len(V),'min fold',min(min((v*t)%1,1-(v*t)%1) for v in V),'>= 1/(N-1)',F(1,N-1))
