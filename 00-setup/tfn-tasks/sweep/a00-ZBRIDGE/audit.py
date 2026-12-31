from fractions import Fraction as Q
def rho(n,k,l):
    return Q(n*l-1,n*k+1)
def choices(n,V):
    D={}
    for i,a in enumerate(V):
        for j,b in enumerate(V):
            if i==j: continue
            H={Q(0)}
            for k in range((a+1)//2):
                for l in range(1,b//2+1):
                    t=rho(n,k,l)
                    if t*a<b:H.add(t)
            D[i,j]=sorted(H)
    return D
def sweep(n,V,R):
    h=[0]*len(V)
    hist=[[] for _ in V]
    while True:
        old=h[:]
        for (i,j),t in R.items():
            z=((n*h[i]+1)*t.numerator+t.denominator)//(n*t.denominator)
            if z>h[j]:
                assert 2*z<=V[j]
                hist[j]=hist[i]+[(i,j,h[i],z)]
                h[j]=z
                if 2*z==V[j]:
                    return None,hist[j]
        if h==old:
            return tuple(h),[]
def minimal(n,V):
    S=choices(n,V)
    R={ij:x[-1] for ij,x in S.items()}
    if sweep(n,V,R)[0]!=None:return None
    for ij,values in S.items():
        lo=-1; hi=len(values)-1
        while hi-lo>1:
            i=(lo+hi)//2
            R[ij]=values[i]
            if sweep(n,V,R)[0] is None:hi=i
            else:lo=i
        R[ij]=values[hi]
    R={ij:r for ij,r in R.items() if r}
    steps=sweep(n,V,R)[1]
    seq=[]
    for (i,j),r in R.items():
        p=S[i,j]
        c=sweep(n,V,{**R,(i,j):p[p.index(r)-1]})[0]
        assert c is not None
        assert r==rho(n,c[i],c[j]+1)
        seq.append((sum(c),c,(i,j,c[i],c[j]+1)))
    seq.sort()
    return R,steps,seq

def ok(n,V,t):
    return 0<t<1 and all(n*min((v*t)%1,(-v*t)%1)>=1 for v in V)

def endpoints(n,V):
    return sorted({t for v in V for k in range((v+1)//2)
        for t in [Q(n*k+1,n*v)] if t<=Q(1,2) and ok(n,V,t)})

# Independent traversal, not the coordinate updates in sweep.
def bfs(n,V,R):
    reached={(i,0) for i in range(len(V))}
    todo=sorted(reached)
    while todo:
        i,k=todo.pop()
        if 2*k>=V[i]:
            return None
        for j,v in enumerate(V):
            for l in range(1,v//2+1):
                if (j,l) not in reached and rho(n,k,l)<=R.get((i,j),0):
                    todo.append((j,l))
                    reached.add((j,l))
    return tuple(max(k for r,k in reached if i==r) for i in range(len(V)))

def weak_least(R,V,tie=None):
    w=[1]*len(V)
    for _ in range(1+sum(V)):
        prior=w[:]
        for (i,j),t in R.items():
            w[j]=max(w[j],(t.numerator*w[i]+t.denominator-1)//t.denominator)
        if tie is not None:
            i,j=tie
            w[i]=w[j]=max(w[i],w[j])
        if any(a>b for a,b in zip(w,V)):return None
        if prior==w:return w
    raise AssertionError('weak update did not terminate')

def audit(n,V):
    print('N',n,'V',V,'rows',len(V))
    D=choices(n,V)
    F={ij:x[-1] for ij,x in D.items()}
    c=sweep(n,V,F)[0]
    assert bfs(n,V,F)==c
    wins=endpoints(n,V)
    assert (c is not None)==bool(wins)
    if wins:
        t=max(Q(n*x+1,n*v) for x,v in zip(c,V))
        assert t==wins[0] and ok(n,V,t)
        print('  stop',c,'first',t,'half closed endpoints',len(wins))
        return
    assert len(V)==n # deliberate extra row, never a counterexample to TF-N
    R,steps,seq=minimal(n,V)
    assert bfs(n,V,R) is None
    assert len(seq)==len(R)
    previous=-1
    cost=[0]*len(V)
    for _,c,edge in seq:
        i,j,k,l=edge
        assert (R[i,j].numerator+R[i,j].denominator)%n==0
        assert c[i]==k and c[j]+1==l and rho(n,k,l)==R[i,j]
        smaller={**R,(i,j):D[i,j][D[i,j].index(R[i,j])-1]}
        assert c==bfs(n,V,smaller)
        cross=[(a,b,s,t) for (a,b),r in R.items()
                for s in range(c[a]+1) for t in range(c[b]+1,V[b]//2+1)
                if rho(n,s,t)<=r]
        assert cross==[edge]
        at=next(u for u,(_,y,_,z) in enumerate(steps) if z>c[y])
        assert at>previous and steps[at]==edge
        previous=at
    for (_,c,(a,b,_,_)),(_,d,(x,y,_,_)) in zip(seq,seq[1:]):
        delta=[h-g for g,h in zip(c,d)]
        assert min(delta)>=0
        assert R[a,b]*delta[a]<delta[b] and R[x,y]*delta[x]>delta[y]
        for i in {b,x}:cost[i]+=1
    assert all(2*t<v for t,v in zip(cost,V))
    w=weak_least(R,V)
    caps=[None]*len(V)
    caps[steps[-1][1]]=2*steps[-1][3]
    for i,j,k,l in reversed(steps):
        bound=caps[j]//R[i,j]
        if caps[i] is None or bound<caps[i]:caps[i]=bound
    assert all(t is not None and t>=v for t,v in zip(caps,V))
    ties=[(i+1,j+1) for i in range(len(V)) for j in range(i+1,len(V))
            if weak_least(R,caps,(i,j)) is not None]
    print('  steps',len(steps),'critical',len(seq),'cost',cost,'weak min',w,'caps',caps,'ties with terminal bound',ties)
    for _,c,(i,j,k,l) in seq:
        print(' ',c,'row',i+1,'->',j+1,'turn',k,'->',l,'ratio',R[i,j])
    if n==7: assert w==V and not ties and caps==V
    if V==[1,2,3,4]:
        assert w==[1,2,2,3] and ok(n,w,Q(1,4))
        assert endpoints(n,w)==[Q(1,4)]
    if V==[3,6,9,12]:assert len(steps)>len(seq)

def back():
    word=[('c',0)]+[(r,k) for k in range(1,7) for r in 'abc']
    edges=list(zip(word,word[1:]))
    r,h=word[-1]
    h*=2
    trace=[h]
    for at in [17,16,0]*3:
        (i,k),(j,l)=edges[at]
        assert j==r and h>0
        r,h=i,((4*k+1)*h-1)//(4*l-1)
        trace.append(h)
    assert trace==[12,13,14,4,4,4,1,1,1,0]
    assert ok(4,[12,13,14],Q(1,26))
    print('CHAIN 6 back',trace,'1/26 safe')

if __name__=='__main__':
    assert __debug__
    back()
    for n,V in [(2,[1]),(4,[1,2,3]),(4,[12,13,14]),(4,[1,2,3,4]),
                (4,[3,6,9,12]),(7,[1,2,3,4,5,6,7])]:
        audit(n,V)
    print('TEST')
