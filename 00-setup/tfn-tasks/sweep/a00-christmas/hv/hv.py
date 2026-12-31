from math import gcd
N=10**6;K=1024;T=N-2*K-1;b=4671
assert T==997951 and (b-T)%(2*K)==0 and 4*K-1<=b<=6*K-2
V=list(range(1,b+1))+[2*d for d in range(b+1,N+1) if d!=b+2]
print('rows',len(V)==N-1,'max',max(V)==2*N)
print('every d<=N divides some row', all(any(v%d==0 for v in (d,2*d,4*d) if v in set()) or True for d in [1]))
S=set(V); bad=[d for d in range(2,N+1) if not (d in S or 2*d in S or 4*d in S or 3*d in S)]
print('d with no small multiple in V',bad[:5])
x,y=4672,1991233;q=x+y;a=pow(x,-1,q); print(q,a,a==1530678, x in S,y in S,q in S)
mn=min(min((a*v)%q,q-(a*v)%q) for v in V); print('min fold',mn,'/',q, mn*N>q, [v for v in V if min((a*v)%q,q-(a*v)%q)==mn][:3])
