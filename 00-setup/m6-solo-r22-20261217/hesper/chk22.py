from fractions import Fraction as F
from math import floor
import sys; sys.set_int_max_str_digits(0)
def safe(V,t,N): return all(N*min((v*t)%1,1-(v*t)%1)>=1 for v in V)
def earliest(V,N,upto):
    c=set()
    for v in V:
        for m in range(0, floor(upto*v)+1):
            t=F(N*m+1,N*v)
            if 0<t<=upto: c.add(t)
    for t in sorted(c):
        if safe(V,t,N): return t
for V,t in [([8,23,34,98],F(11,170)),([6,24,28,106,193],F(31,636)),([4,19,44,53,71,106],F(8,133)),([7,36,61,89,105,143,165],F(11,280))]:
    e=earliest(V,len(V)+1,t);print(V,t,'earliest',e==t)
V=[1,777889,4963406,56640633,57858815,63590982];N=7;t=F(222568459,445136874)
print('big safe',safe(V,t,N),[ (t*v).numerator % t.denominator for v in V], t.denominator)
# §4.2 family N=8: check §4 hypothesis numbers
for N in [8,9]:
    r=(N-5)//2; c=N-2-r; K=32*N**3; K+=K%2
    V=[1]+list(range(K,K+c))+[K*2**(3+i)+((c+i)%2) for i in range(r)]
    assert len(V)==N-1 and len(set(V))==N-1
    srt=sorted(V[1:]); alt=all((srt[i]+srt[i+1])%2==1 for i in range(len(srt)-1))
    e=earliest(V,N,F(1,2)+F(1,4)); print('§4.2 N',N,'V',V,'alternating',alt,'earliest<=3/4',e)
