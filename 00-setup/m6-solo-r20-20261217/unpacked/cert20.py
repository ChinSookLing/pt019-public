"""Separate exact YES / NO checker. No solver, simplex, lattice reduction or factorization."""
from fractions import Fraction as F
from math import floor,ceil,gcd
import json
def need(test):
    if not test:raise ValueError('invalid certificate')
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
def pack(x):
    if isinstance(x,F):return str(x.numerator)+'/'+str(x.denominator)
    if isinstance(x,(tuple,list)):return [pack(i) for i in x]
    if isinstance(x,dict):return {str(k):pack(v) for k,v in x.items()}
    return x
def dumps(x):
    return json.dumps(pack(x),separators=(',',':'))
def loads(s):
    def rec(x):
        if isinstance(x,str) and x.count("/") == 1 and x.split("/")[0].lstrip("-").isdigit() and x.split("/")[1].isdigit():return F(x)
        if isinstance(x,dict):return {int(k) if k.lstrip('-').isdigit() else k:rec(v) for k,v in x.items()}
        if isinstance(x,list):return [rec(v) for v in x]
        return x
    return rec(json.loads(s))

def dualrow(U):
    # inverse of row array of basis vectors
    n=len(U)
    need(all(len(r)==n and all(type(a)==int for a in r) for r in U))
    T=[[F(a) for a in r]+[F(int(i==j)) for j in range(n)] for i,r in enumerate(U)]
    for i in range(n):
        j=next(j for j in range(i,n) if T[j][i])
        T[i],T[j]=T[j],T[i]
        p=T[i][i]; T[i]=[t/p for t in T[i]]
        for j in range(n):
            if j!=i:
                c=T[j][i]
                T[j]=[v-c*t for v,t in zip(T[j],T[i])]
    need(all(x.denominator==1 for row in T for x in row[n:]))
    return [row[-1] for row in T]

def inequalities(V,A,d):
    # Equivalent scaled inequalities in the canonical first-occurrence order.
    X=sorted(set(A));p=len(X);n=len(A)+1; q=p+1
    size=p+(d!=None)
    rows={}
    def put(i,c,j,e,t):
        v=[0]*size;v[i]+=c;v[j]+=e
        g=gcd(*v) or 1
        z=tuple(2*x//g for x in v);b=2*(t//g)+1
        if any(z) or b<0:rows[z]=min(b,rows.get(z,b))
    groups=[[v for v,a in zip(V,A) if a==x] for x in X]
    for i,x in enumerate(X):
        put(i,-1,i,0,0);put(i,1,i,0,x-1)
        for j,y in enumerate(X):
            a=min(groups[i]);b=max(groups[j])
            put(i,b*n,j,-a*n,n*a-a-b)
            if d is None:put(i,y*q,j,-x*q,q*x-x-y)
        if d is not None:
            put(i,d*q,p,-x*q,-d)
            put(i,-d*q,p,x*q,d*(q-1))
    if d is not None:
        put(p,-1,p,0,-1);put(p,1,p,0,d-1)
    return list(rows),list(rows.values()),[0]*p+([1] if d else [])

def proof(M,b,w,h,D,node):
    n=len(w)
    def combo(y):
        need(len(y)==len(M) and all(type(a) in (int,F) and a>=0 for a in y))
        return [dot(col,y) for col in zip(*M)],dot(y,b)
    kind=node[0]
    if kind=='void':
        y=node[1];row,value=combo(y)
        need(not any(row) and value<=0 and sum(y)>0)
    elif kind=='gcd':
        need(gcd(h,D,*w)>1)
    elif kind=='line':
        need(n==1)
        if any(x[0]==0 and t<0 for x,t in zip(M,b)):return
        l=max(ceil(F(t,x[0])) for x,t in zip(M,b) if x[0]<0)
        u=min(floor(F(t,x[0])) for x,t in zip(M,b) if x[0]>0)
        if l>u:return
        co=[(1,1)]
        for c in node[1]:
            need(type(c)==int and c>1 and D%c==0 and gcd(c,w[0])==1)
            need(all(gcd(c,a)==1 for a,_ in co))
            co += [(a*c,-s) for a,s in co]
        free=0
        for a,sign in co:
            z=0 if a==1 else -h*pow(w[0],-1,a)%a
            free+=sign*((u-z)//a-(l-1-z)//a)
        need(free==0)
    elif kind=='split':
        _,U,low,high,kids=node
        need(n>=2 and len(U)==n)
        last=dualrow(U)
        m,t=combo(low);p,s=combo(high)
        need(m==[-a for a in last] and p==last)
        start=ceil(-t);end=floor(s)
        need(len(kids)==max(0,end-start+1))
        R=[[dot(r,v) for v in U] for r in M];c=[dot(w,v) for v in U]
        for k in range(start,end+1):
            proof([r[:-1] for r in R],[x-k*r[-1] for r,x in zip(R,b)],c[:-1],h+c[-1]*k,D,kids[k])
    else:need(False)

def verify(V,A,d,ans):
    need(len(V)>0 and len(V)==len(A) and all(type(x)==int and x>0 for x in (*V,*A)))
    need(d is None or type(d)==int and d>=2)
    if 'empty' in ans:
        need('t' not in ans and 's' not in ans)
        proof(*inequalities(V,A,d),0,d or 1,ans['empty'])
        return True
    n=len(V)+1;q=len(set(A))+1
    t,s=ans['left'],ans['s']
    need(type(t)==type(s)==F and 0<t and 0<t%1==ans['t']<1 and 0<s<1)
    need(d is None or s.denominator==d)
    for v,a,j in zip(V,A,ans['J'],strict=True):
        need(type(j)==int and 1<=q*(a*s-j)<=q-1 and 1<=n*(v*t-j)<=n-1)
    need(t==max(F(n*j+1,n*v) for j,v in zip(ans['J'],V)))
    need(ans['right']==min(F(n*j+n-1,n*v) for j,v in zip(ans['J'],V)))
    return True

