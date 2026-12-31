"""Independent check of PT019 SEP on the supplied 152 inputs only; no search by N."""
from sep import *
from descent import crit, choices, descent, normmod, height_check, check_packing

def check(V,t,N):
    return all(F(1,N)<=w*t%1<=1-F(1,N) for w in V)
def can(l,r,v,N):
    return ceil(v*l-1+F(1,N))<=floor(v*r-F(1,N))
def input_table():
    with open('w1_table.csv',encoding='utf-8') as f:
        Vals=[literal_eval(row['V']) for row in csv.DictReader(f)]
    assert len(set(Vals))==len(Vals)==152
    return sorted(Vals)
def dirs_ok(V):
    # Independent special case of e_B failure: scan both endpoints and all cells.
    N=len(V)+1;B=V[-1];C=V[:-1]
    return any(can(l,r,B,N) and band(C,n,N-1)[0]<=band(C,n,N-1)[1]
               for n,l,r in words(C,N))

def independently(V,v):
    # All closed components, not just endpoints; reflection is only for reporting.
    C=tuple(w for w in V if w!=v);N=len(V)+1;q=F(1,N)
    for n,l,r in words(C,N):
        if can(l,r,v,N):continue
        assert v*r-q<round(v*l)<v*l+q
        k=round(v*l)
        k=min(k,v-k)
        edges=[]
        for i,h in zip(C,n):
            if i>=v or 2*v>(N-2)*i:continue
            if l==(h+q)/i:edges.append(l-2*q/i)
            if r==(h+1-q)/i:edges.append(r+2*q/i)
        yield l,r,k,[t for t in edges if check(V,t,N)]
def trace(V,v,b):
    N=len(V)+1;C=tuple(w for w in V if w!=v)
    out=[]
    for n,s,t in words(C+(b,),N):
        l,r=band(C,n[:-1],N)
        if can(l,r,v,N):
            p=ceil(v*l-1+F(1,N));x=max(l,(p+F(1,N))/v)
            assert x<=r and check(V,x,N)
            route='inside'
        else:
            x=next(z for L,R,k,E in independently(V,v) if L==l and R==r for z in E)
            assert check(V,x,N)
            route='jump'
        if s<=F(1,2):out.append((str(s),str(t),route,str(x)))
    assert out
    return out

def check_descent():
    pts=input_table();cases=[];counts=Counter();heights=[0]*3
    for V in pts:
        N=len(V)+1
        heights=[i+j for i,j in zip(heights,height_check(V,words,band))]
        PB=dirs_ok(V); assert PB==(V[-1] not in old_pool(V[:-1]))
        red=descent(V); counts[PB, bool(red)]+=1
        if not PB:cases.append(V)
        for v in V:
            if v==1:continue
            H=crit(V,v)
            check_packing(N,v,H[-1])
            for l,r,k,E in independently(V,v):
                if k:
                    assert k in H[-2]
                    if k not in H[-1]:assert E
                for b in choices(N,v,H[-1]):
                    if can(l,r,b,N):assert E
        if red:trace(V,*red[:2])
        else:print('D fails',V,'P_B',PB)
    print('P_B, descent',sorted(counts.items()))
    print('all deletions, new components; trapped new; trapped H=1',heights)
    assert len(cases)==7 and counts[False,False]==0
    print('Distinct retained inputs; all possible B failing P_B:')
    for C in sorted({V[:-1] for V in cases}):
        pool=old_pool(C)
        assert set(pool)=={V[-1] for V in cases if V[:-1]==C}
        print(C,pool)
    for V in cases:
        v,b,H=descent(V);print('descent',V,'v,b',v,b,'K',H)
        print('all reduced components in first half, 1 result each:',trace(V,v,b))
        print('without outer edge',descent(V,False))
    V=(1,4,5,6,7,11)
    assert not descent(V,False)
    for v in V[1:]:
        rows=[];covered=set()
        for l,r,k,E in independently(V,v):
            if l>F(1,2):continue
            H=[b for b in range(1,v) if can(l,r,b,7)]
            if not set(H)<=covered:rows.append((str(l),str(r),H))
            covered.update(H)
        print('plain trap obstruction',v,rows)
        assert covered==set(range(1,v))
    assert check(V,F(13,42),7) and check((1,2,4,5,6,7),F(5,14),7)
    assert not check(V,F(5,14),7)
    return cases

def check_alt(V):
    # Fastest two-only A, at the first cut; fixed A, only replace T by w.
    B,T=V[-1],V[-2]; N=len(V)+1
    A=tuple((v+T)//(2*T) for v in V)
    assert A[:-2]==(0,)*(N-3) and A[-2]==1
    assert max(abs(a*w-b*v)*2-(v+w) for (v,a),(w,b) in combinations(zip(V,A),2))<0
    for w in V[:-2]:
        d=w-T;W=tuple(v+d*a for v,a in zip(V,A))
        if min(W)<=0:continue
        for n,u,z in words(W,N-1):
            for b in sorted({floor(d*u),ceil(d*u)}):
                p=tuple(k-a*b for k,a in zip(n,A))
                l,r=band(V,p,N)
                if l<=r:
                    assert check(V,l,N) and check(W,u,N-1)
                    print('two-fast',V,'aB,w,u,b,t',A[-1],w,u,b,l)
                    return True
    return False

def check_sep(Vals):
    ct=Counter();ix=Counter()
    for V in Vals:
        assert check_alt(V)
        for A in letters(V[:-1]):
            for R in blocks(V,A):
                z,info=proofrow(R)
                if R[-1]:
                    assert z!='OK'
                else:
                    ct[z]+=1
                    if z=='OK':ix[V]+=1
        assert ix[V]
    print('all retained records at new heights',sorted(ct.items()))
    print('successful record count, not disjoint',sorted(ix.items()))
    for V,c,d,b,l in [((1,3,4,5,7,11,18),1,-1,0,F(1,8)),
                       ((1,4,5,6,7,11,13),1,-2,-1,F(41,88)),
                       ((2,6,7,8,10,13,14),0,1,0,F(17,64))]:
        A=tuple((w+1)//3 for w in V[:-1]);B=V[-1]
        R=next(q for q in blocks(V,A) if q[2:4]==(c,d) and q[6]==b and q[9]==l)
        print('third',fmt(R),proofrow(R))
        for a in R[11]:
            S=R[:11]+((a,),)+R[12:]
            print(' aB',a,'default',a==(B+1)//3, proofrow(S))
    V=(2,6,7,8,10,13,14);A=(1,2,2,3,3,4,4)
    u=F(11,14);t=F(17,64)
    assert check(V,t,8) and check(A,u,7)
    assert tuple(floor(v*t) for v in V)==tuple(floor(a*u) for a in A)
    print('fixed alignment by aB=4, b=0',t,u,tuple(floor(v*t) for v in V))
    V=(1,3,5,80)
    R=next(r for r in blocks(V,(0,0,1)) if r[2:4]==(1,-4) and r[6]==-1)
    print('simultaneous lock',fmt(R),proofrow(R))
    assert proofrow(R)[0]=='lock+' and check(V,F(6,25),5)
    print('lock example feasible at 6/25')
if __name__=='__main__':
    assert __debug__
    vals=check_descent()
    check_sep(vals)
    from project import review
    review(input_table())
    print('SEP: all checks OK')
