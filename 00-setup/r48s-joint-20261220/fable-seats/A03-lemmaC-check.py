from fractions import Fraction as F
def d(x): x=x-int(x); x=x if x>=0 else x+1; return min(x,1-x)
def check(v):
    q=len(v); L=1
    import math
    for x in v: pass
    # candidate times: k/(x+y), k/(2x) etc; brute over denominators up to 4*max
    best=F(-1);ts=[]
    for D in range(1,4*sum(v)+1):
        for k in range(D+1):
            t=F(k,D); m=min(d(x*t) for x in v)
            if m>best: best=m;ts=[t]
            elif m==best and t not in ts: ts.append(t)
    print(v,'delta*',best,'q',q, 'nontrivial',best<F(1,q))
    for t in ts:
        for m in range(2,q):
            ok=[x for x in v if d(x*t)>=F(1,q) and d(m*x*t)<=best]
            print(' t*',t,'m',m,'rows',ok,[d(x*t) for x in v])
check((1,3,4))
