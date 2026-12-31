from fractions import Fraction as F
exec(open('sq.py').read().split('def crit')[0])
def primes(a,b): return [p for p in range(a,b+1) if p>1 and all(p%d for d in range(2,int(p**.5)+1))]
for N,lo in [(40,100),(50,150),(60,200)]:
    P=[p for p in primes(lo,5000)][:N-2]; V=[1]+P; pm=max(P); S=sum(F(1,p) for p in P)
    lowc=(2+2*S)/(N*N); hic=F(1,2*pm)
    print(N,"pmax",pm,"window",float(lowc),float(hic))
    if lowc<hic:
        c=(lowc+hic)/2
        a=A(V,c); r=(1-N*c)**2
        print(" c=",c,"A=",float(a),"RHS=",float(r),"A<RHS",a<r, "A-RHS",float(a-r))
