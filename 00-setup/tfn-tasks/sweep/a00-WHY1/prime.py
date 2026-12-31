"""Return one (numerator, denominator) directly, or None if this rule is not applicable."""
from math import isqrt,gcd
def prime(q):
    return q>=2 and all(q%i for i in range(2,isqrt(q)+1))
def candidates(n,q):
    assert 3*n<2*q<=4*n and prime(q)
    for d in range(1,n+1):
        a=pow(d,-1,q)
        if d+q<=2*n:
            yield (2*n*((a*d-1)//q)+1,2*n*d)
        elif n+d<q:
            yield (a,q)
        else: yield (1,d)
def read_time(n,raw):
    assert n>=2 and len(raw)==n-1 and all(raw)
    g=gcd(*raw);v=[abs(t)//g for t in raw]
    q=next((p for p in range(2*n,max(max(v),3*n//2),-1) if prime(p)),None)
    if q is None:return None
    for a,d in candidates(n,q):
        if all(n*min(a*w%d,(-a*w)%d)>=d for w in v):return a,d*g
    raise AssertionError('the prime condition held')
if __name__=='__main__':
    from sys import argv
    if len(argv)>1:print(read_time(int(argv[1]),list(map(int,argv[2:]))))
    else:
        ct=tests=0
        for n in range(2,161):
            for q in range(3*n//2+1,2*n+1):
                if not prime(q):continue
                used=set()
                for a,d in candidates(n,q):
                    assert 0<a<d
                    for w in range(1,q):
                        tests+=1
                        if n*min(a*w%d,(-a*w)%d)<d:
                            assert w not in used
                            used.add(w)
                ct+=1
        print('PAIR CHECK',ct,'MODULAR CHECKS',tests)
        print('SIGNED EXAMPLE',read_time(6,[-4,12,16,-20,36]))
