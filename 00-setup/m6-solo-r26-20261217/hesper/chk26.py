from math import lcm
def safe_q(v,q,D,N): r=(v*q)%D; return N*min(r,D-r)>=D
# §2 R25 example
D=84;N=4;S=[q for q in range(0,43) if safe_q(1,q,D,N)]
b1={q for q in S if not safe_q(3,q,D,N)}; b2={q for q in S if not safe_q(7,q,D,N)}
print('R25ex',len(S),len(b1),len(b2),len(b1&b2),len(S)-len(b1)-len(b2)+len(b1&b2),[q for q in S if q not in b1|b2])
# tree counterexample
N=6;D=2520;S=[q for q in range(0,1261) if safe_q(1,q,D,N) and safe_q(3,q,D,N)]
B={w:{q for q in S if not safe_q(w,q,D,N)} for w in (4,5,7)}
print('tree',len(S),[len(B[w]) for w in (4,5,7)],len(B[4]&B[5]),len(B[4]&B[7]),len(B[5]&B[7]))
full=[q for q in S if all(q not in B[w] for w in B)]; print('full',len(full),full[0],full[0]/D)
# §5.2 C=2G_D-G_2D and parity, brute over small sets
import itertools
def comps(U,N):
    D=2*N*lcm(*U)*2; s=[all(safe_q(v,q,D,N) for v in U) for q in range(D)]
    return sum(1 for q in range(D) if s[q] and not s[q-1])
def G(U,N,D): return sum(all(safe_q(v,q,D,N) for v in U) for q in range(D))
bad=0;cnt=0
for N in range(3,7):
  for U in itertools.combinations(range(1,11),N-1):
    D0=N*lcm(*U); C=comps(U,N); cnt+=1
    if C!=2*G(U,N,D0)-G(U,N,2*D0): bad+=1
    if C%2!=all(u%2 for u in U): bad+=1
print('identity/parity sets',cnt,'bad',bad)
