"""A03 check of Sol RV-KEY17 S2/S4 claims (exact ints)."""
import sys
from math import gcd
from functools import reduce
from fractions import Fraction as F
sys.path.insert(0,'/workspace/work/sweep/key17/a00/PT019-KEY-17-A00')
import terminal17 as T
def lhs(W,a,d): n=len(W)+1; return [n*min((a*v)%d,d-(a*v)%d) for v in W]
def ok(W,a,d): return 0<a<d and min(lhs(W,a,d))>=d
C=(1,2,16,21,31,33)
print('S4.1 C-only min lhs for (8k+1)/128, k=0..15:',[min(lhs(C,8*k+1,128)) for k in range(16)])
for b in (1,3,3001):
    M=156009*b; W=C+(M,); N=8
    print('b',b,'M',M,'<=28^6',M<=28**6,'b%5',b%5,'gcd',reduce(gcd,W),
          '1/8 ok',ok(W,1,8),'any k/16',any(ok(W,k,16) for k in range(16)),
          'w=16 endpoints ok',[k for k in range(16) if ok(W,8*k+1,128)],
          '1/5 ok',ok(W,1,5), '17,19,21,23 | M', all(M%p==0 for p in (17,19,21,23)))
    if M<10**6:
        r=T.read(W); print('   reader',r, 'D3', ok(W,r[1],r[2]) if r else None)
    else:
        # reader endpoint list is sum|v| ~ M: run only scanner+grid, then endpoints of small rows
        hits=[(v,k) for v in C for k in range(v) if ok(W,N*k+1,N*v)]
        print('   endpoints on small rows passing:',hits[:6],'... count',len(hits))
# S2 first example: alpha_7 = 1/128 -> 57/128
print('S2: 7/16+1/128 =',F(7,16)+F(1,128))
