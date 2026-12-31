"""A03 Hesper independent exact checks for KEY-9 (own code; no author module imported).
Exact integers / Fractions only.  Sections a..f follow the A03 plan (paper §8.1 list)."""
import sys, random, re, glob
from fractions import Fraction as Fr
from math import gcd, lcm, ceil, comb
from itertools import combinations
from functools import reduce

random.seed(20261227)
LEANDIR='/workspace/work/sweep/key9/a00/PT019-KEY-9-A00/lean'

def fd(v,t):                       # folded residue numerator of v*t over den(t)
    a,d=t.numerator,t.denominator; r=(v*a)%d; return min(r,d-r)
def d3(N,W,t):
    return 0<t<1 and all(N*fd(v,t)>=t.denominator for v in W)
def holes(N,W,L,R):                 # open forbidden intervals ((Nh-1)/(Nv),(Nh+1)/(Nv)) meeting [L,R]
    out=[]
    for v in W:
        h0=max(0,(L*v).__floor__()-1); h1=(R*v).__ceil__()+1
        for h in range(h0,h1+1):
            a=Fr(N*h-1,N*v); b=Fr(N*h+1,N*v)
            if b>L and a<R: out.append((a,b))
    return out
def first_safe(N,W,L,R):
    """smallest point of closed [L,R] outside every open hole, or None (linear sweep)"""
    x=L
    for a,b in sorted(holes(N,W,L,R)):
        if a>=x: break          # x lies in a gap (open holes): safe
        if b>x: x=b
        if x>R: return None
    return x if x<=R else None
def solve(N,W):                    # first D3 time in (0,1) by sweep, verified
    t=first_safe(N,W,Fr(0),Fr(1))
    if t is not None and not (0<t<1): t=None
    if t is not None: assert d3(N,W,t)
    return t
OUT=[]
def say(*a):
    s=' '.join(str(x) for x in a); print(s); OUT.append(s)

# ---------- a) five seat tables ----------
def sec_a():
    say('== a) seat tables (N=6, p=11, a=3, j0=floor(3M/11), W_j=[(6j+1)/(6M),(6j+5)/(6M)])')
    T=[('Neon',(23,24,36,60,147),5,Fr(43,138),Fr(2,13),[6,4,6,3,5]),
       ('Sol',(619,661,772,1061,2204),5,Fr(3637,13224),Fr(1,3),[1]*5),
       ('Opus',(67,112,157,269,334),5,Fr(577,2004),Fr(1,3),[1]*5),
       ('Fable',(177,189,223,225,1104),6,Fr(373,1338),Fr(5,14),[3,7,5,5,4]),
       ('Puck',(67,68,80,82,224),6,Fr(29,96),Fr(1,3),[1]*5),
       ('A',(288,298,1224,1435,3568),1,None,Fr(5845,21408),None),
       ('B',(288,397,1015,1743,3370),1,None,Fr(2857,10458),None),
       ('C',(299,408,1092,1710,3887),2,None,Fr(6373,23322),None)]
    for tag,W,expect,nxt,rep,res in T:
        M=max(W); assert pow(M,-1,11)==3 or tag in 'ABC', tag
        j0=3*M//11; nb=0
        while True:
            L=Fr(6*(j0+nb)+1,6*M); R=Fr(6*(j0+nb)+5,6*M)
            if first_safe(6,W,L,R) is None: nb+=1
            else: break
        ok_next = nxt is None or (Fr(6*(j0+nb)+1,6*M)<=nxt<=Fr(6*(j0+nb)+5,6*M) and d3(6,W,nxt))
        ok_rep = d3(6,W,rep) and (res is None or [fd(v,rep) for v in W]==res)
        say(f'  {tag:5s} W={W} M%11={M%11} j0={j0} blocked={nb} (paper {expect}) next-pt {nxt} ok={ok_next} reported {rep} D3={ok_rep} folds={[fd(v,rep) for v in W]}')
        assert nb==expect and ok_next and ok_rep
    # Neon 24 alone seals W42, W43
    for j in (42,43):
        assert first_safe(6,[24],Fr(6*j+1,882),Fr(6*j+5,882)) is None
    say('  Neon: row 24 alone covers W42 and W43 (M=147): True;  5*24=120<147:',5*24<147)

# ---------- b) unbounded family ----------
def sec_b():
    say('== b) family M=660L+26, W=(1,M-13,M-12,M-10,M), L=1..40')
    for L in range(1,41):
        M=660*L+26; W=(1,M-13,M-12,M-10,M)
        assert [v%11 for v in W]==[1,2,3,5,4]
        j0=3*M//11; assert j0==180*L+7
        for j in range(j0,j0+L):
            Lw=Fr(6*j+1,6*M); Rw=Fr(6*j+5,6*M)
            assert Fr(3,11)<=Lw and Rw<=Fr(151,550)
            assert first_safe(6,W,Lw,Rw) is None
        assert d3(6,W,Fr(1,6)) and [v%6 for v in W]==[1,1,2,4,2] and [fd(v,Fr(1,6)) for v in W]==[1,1,2,2,2]
    say('  L=1..40: first L windows from j0=180L+7 all fully blocked; windows inside [3/11,151/550]; 1/6 passes; residues v mod 6 = 1,1,2,4,2 (as listed in the paper), folded = 1,1,2,2,2: OK')

# ---------- c) criteria (P), (F) ----------
def G(m,u,v):
    g=gcd(u,v); return g*(-(-(u+v)//(m*g)))
def Ffee(N,w,b):
    g=gcd(w,b); return g*((w+b-1)//(N*g))
def Tcut(N,U,k):
    return max(-(-2*k*u*v//(N*G(N-k,u,v)-u-v)) for u in U for v in U)
def segI(N,U,y):
    L=max(Fr(N*((w*y).__floor__())+1,N*w) for w in U)
    R=min(Fr(N*((w*y).__floor__()+1)-1,N*w) for w in U)
    return L,R
def sec_c():
    say('== c) criteria (P) and (F) on random tables')
    say(f'  T values: Neon core (23,24,36,60) N=6 -> {Tcut(6,(23,24,36,60),1)} (old 5*60=300);'
        f' Fable (177,189,223,225) -> {Tcut(6,(177,189,223,225),1)} (old 5*225=1125);'
        f' base12 core (3,5,12) N=5 -> {Tcut(5,(3,5,12),1)} (old 4*12=48)')
    assert Tcut(6,(23,24,36,60),1)==146 and Tcut(6,(177,189,223,225),1)==1091 and Tcut(5,(3,5,12),1)==15
    stats=dict(P_claims=0,P_ok=0,F_claims=0,F_ok=0,F_eq=0,F_eq_fail=0,diag_bind_P=0,diag_bind_F=0,Delta_ok=0,cut_implies_P=0,cut_cases=0)
    trials=0
    while trials<3000:
        N=random.randint(4,8)
        top=random.choice([30,200,1000,3000])
        W=sorted(random.sample(range(1,top),N-1))
        trials+=1
        # (P): sorted cut, every admissible k
        for k in range(1,N):
            if 4*k>N+2: break
            m=N-k; U=W[:N-1-k]; V=W[N-1-k:]; S=min(V)
            y=solve(m,U)
            if y is None: continue
            L,R=segI(N,U,y)
            # |I| formula, Delta >= G_m
            u=max(U,key=lambda w:Fr(N*((w*y).__floor__())+1,N*w)); v=min(U,key=lambda w:Fr(N*((w*y).__floor__()+1)-1,N*w))
            j=(u*y).__floor__(); h=(v*y).__floor__()+1; D=h*u-j*v
            assert L==Fr(N*j+1,N*u) and R==Fr(N*h-1,N*v) and R-L==Fr(N*D-u-v,N*u*v)
            assert m*D>=u+v and D%gcd(u,v)==0 and D>=G(m,u,v); stats['Delta_ok']+=1
            P=all(S*(N*G(m,a,b)-a-b)>=2*k*a*b for a in U for b in U)
            if S>=m*max(U):
                stats['cut_cases']+=1; stats['cut_implies_P']+=P
            if P:
                stats['P_claims']+=1
                need=max(Fr(2*k*a*b,N*G(m,a,b)-a-b) for a in U for b in U)
                if all(a==b for a in U for b in U if Fr(2*k*a*b,N*G(m,a,b)-a-b)==need): pass
                if any(Fr(2*k*a*a,N*G(m,a,a)-2*a)==need for a in U): stats['diag_bind_P']+=1
                t=first_safe(N,W,L,R)
                if t is not None: assert d3(N,W,t); stats['P_ok']+=1
                else: say('  (P) FAIL',N,W,k,y,L,R)
        # (F): k=1, any deleted row b
        for b in W:
            U=[w for w in W if w!=b]; m=N-1
            y=solve(m,U)
            if y is None: continue
            L,R=segI(N,U,y)
            u=max(U,key=lambda w:Fr(N*((w*y).__floor__())+1,N*w)); v=min(U,key=lambda w:Fr(N*((w*y).__floor__()+1)-1,N*w))
            lhs=[(x,z,z*Ffee(N,x,b)+x*Ffee(N,z,b),b*G(m,x,z)) for x in U for z in U]
            Fall=all(l<r for _,_,l,r in lhs)
            if Fall:
                stats['F_claims']+=1
                if any(x==z and l==r-1 for x,z,l,r in lhs): stats['diag_bind_F']+=1
                t=first_safe(N,W,L,R)
                if t is not None: assert d3(N,W,t); stats['F_ok']+=1
                else: say('  (F) FAIL',N,W,b,y,L,R)
                # author's explicit exit: try L, else right end of its hole
                if d3(N,[b],L): te=L
                else:
                    z=(b*L+Fr(1,2)).__floor__(); te=Fr(N*z+1,N*b)
                assert L<=te<=R and d3(N,W,te)
            elif all(l<=r for _,_,l,r in lhs):
                stats['F_eq']+=1
                t=first_safe(N,W,L,R)
                if t is None: stats['F_eq_fail']+=1
    say('  tables:',trials,stats)
    assert stats['P_claims']==stats['P_ok'] and stats['F_claims']==stats['F_ok'] and stats['cut_implies_P']==stats['cut_cases']
    # directed equality probe: tables where (F) has some equality (not claimed) and I has no time
    eqblock=0;eqtot=0
    for N in range(4,7):
        for W in combinations(range(1,23),N-1):
            for b in W:
                U=[w for w in W if w!=b]
                lhs=[(z*Ffee(N,x,b)+x*Ffee(N,z,b),b*G(N-1,x,z)) for x in U for z in U]
                if all(l<=r for l,r in lhs) and any(l==r for l,r in lhs):
                    y=solve(N-1,U)
                    if y is None: continue
                    eqtot+=1
                    L,R=segI(N,U,y)
                    if first_safe(N,W,L,R) is None: eqblock+=1
    say(f'  equality cases of (F) (some pair with =, all <=), N=4..6, values<=22: {eqtot}; of these I fully blocked: {eqblock}  (paper: equality cannot be declared a pass)')

# ---------- d) certificates ----------
def parse_tiles():
    certs=[]
    for f in sorted(glob.glob(LEANDIR+'/Tile*.lean')):
        txt=open(f).read()
        for m in re.finditer(r'theorem sec(\d)((?:_\d+)*) : Panel (\d+) (\d+) (\d+) \[([\d, ]*)\] :=\s*panel_sound \(cs:=\[(.*?)\]\) \(by decide',txt,re.S):
            n=int(m.group(3)); B=int(m.group(4)); lo=int(m.group(5))
            P=[int(x) for x in m.group(6).split(',') if x.strip()]
            body=m.group(7)
            items=eval('['+body+']')
            tails=[(x,y) for x in range(lo+1,B+1) for y in range(x+1,B+1)]
            assert len(items)==len(tails),(f,P)
            for (x,y),(a,d,T,path) in zip(tails,items):
                certs.append((n,tuple(P+[x,y]),Fr(a,d),T,path))
    return certs
def check_cert(n,U,y,T,path):
    assert n>=4 and len(U)==n-2 and d3(n-1,U,y)
    assert all(T*(n*G(n-1,u,v)-u-v)>=2*u*v for u in U for v in U)
    c=1
    for q,A in path:
        assert q>=2
        for a in A:
            assert 0<a<c*q and d3(n,U,Fr(a,c*q))
        for r in range(1,q):
            assert any(n*min(a*r%q,(-a*r)%q)>=q for a in A)
        c*=q
    assert c>=T
    return c
def my_read(n,U,y,T,path,g,b):
    if b%g:
        # brute over the g shifts (y+j)/g: own search, no modular-inverse shortcut
        z=gcd(g,b); h=g//z
        # only h distinct phases of b matter: j mod h
        best=None
        if h<=10**5:
            for j in range(h):
                t=(y+j)/g
                if d3(n,[b],t): best=t;break
        else:
            # phases of b*(y+j)/g are frac(b*y/g)+i/h (i=j*(b/z) mod h); aim i at the half-turn
            base=(b*y/g)%1
            i=(((Fr(1,2)-base)*h)+Fr(1,2)).__floor__()%h
            j=(i*pow(b//z,-1,h))%h
            best=(y+j)/g
        assert best is not None
        t=best
    else:
        w=b//g; c=1; t=None
        for q,A in path:
            if w%(q*c):
                for a in A:
                    if d3(n,[w],Fr(a,c*q)): t=Fr(a,c*q*g);break
                assert t is not None
                break
            c*=q
        if t is None:
            assert w>=T
            L,R=segI(n,U,y)
            # core rows are safe on all of I; only row w matters.  Holes of w are disjoint with
            # gaps (N-2)/(Nw)>0, so the first w-safe point >= L is L itself or the right end of L's hole.
            z=(w*L).__round__()
            s=L if d3(n,[w],L) else Fr(n*z+1,n*w)
            assert L<=s<=R and d3(n,list(U)+[w],s)
            t=s/g
    assert d3(n,[g*u for u in U]+[b],t)
    return t
def sec_d():
    say('== d) §5 certificates (parsed from lean/Tile00..15)')
    certs=parse_tiles()
    by={4:0,5:0,6:0}
    for n,U,y,T,path in certs: by[n]+=1
    say('  parsed cores:',by,'total',len(certs),'expected',comb(30,2),comb(30,3),comb(24,4))
    assert by=={4:435,5:4060,6:10626}
    # domain completeness
    for n,B in ((4,30),(5,30),(6,24)):
        assert set(U for m,U,*_ in certs if m==n)==set(combinations(range(1,B+1),n-2))
    maxq=0;maxst=0
    for n,U,y,T,path in certs:
        check_cert(n,U,y,T,path); maxq=max(maxq,max(q for q,_ in path)); maxst=max(maxst,len(path))
        assert T==Tcut(n,U,1) or T>=Tcut(n,U,1)
    say(f'  all {len(certs)} certificates statically verified (child time passes N-1, T satisfies (P) k=1, numerators core-safe, every nonzero residue covered, c>=T); max q {maxq}, max batches {maxst}')
    sample=random.sample(certs,300); nread=0;branch={'gnotb':0,'batch':0,'segment':0}
    for n,U,y,T,path in sample:
        for _ in range(8):
            g=random.choice([1,2,3,random.randint(1,10**6),random.randint(1,10**30)])
            mode=random.random()
            c=1
            for q,_ in path: c*=q
            if mode<0.3: b=random.randint(1,10**40)
            elif mode<0.6: b=g*c*random.randint(1,10**20)   # forces segment branch
            elif mode<0.8: b=g*random.randint(1,10**30)
            else: b=g*random.choice([1,T-1 if T>1 else 1,T,c])
            if b%g: branch['gnotb']+=1
            else:
                w=b//g; cc=1;hit=False
                for q,_ in path:
                    if w%(q*cc): hit=True;break
                    cc*=q
                branch['batch' if hit else 'segment']+=1
            my_read(n,U,y,T,path,g,b); nread+=1
    say(f'  300 sampled certificates x 8 random (g,b) (g up to 1e30, b up to ~1e53): {nread} reads, all D3 on gU+{{b}}; branches {branch}')
    # Neon chain
    U=(23,24,36,60); y=Fr(1,115); path=[(16,[1,3]),(6,[1]),(6,[5])]
    c=check_cert(6,U,y,146,path)
    say(f'  Neon chain {path}, y=1/115, T=146: verified, denominators 16,96,576, final c={c}; b=147 at 1/16 D3={d3(6,(23,24,36,60,147),Fr(1,16))}')
    for g in (1,7,10**25+3):
        for b in (147,576*g,576*g*(10**50+1),g*1,g*145,g*146,10**70+1):
            my_read(6,U,y,146,path,g,b)
    say('  Neon chain read for g in {1,7,1e25+3} x 7 b-values: all D3 OK')

# ---------- e) residual audit ----------
def residual_start(N,B):
    out=[]; n=N-1; lim=max(2*N,(9*N)//4-30)
    for vs in combinations(range(1,B+1),n):
        if reduce(gcd,vs)!=1: continue
        if vs[-1]<=lim: continue
        if any(vs[n-k]>=(N-k)*vs[n-k-1] for k in range(1,N-1) if 4*k<=N+2): continue
        if N>=5 and any(max(C)<=(N-3)*reduce(gcd,C) for C in (tuple(vs[i] for i in range(n) if i not in pr) for pr in combinations(range(n),2))): continue
        out.append(vs)
    return out
def sec_e():
    say('== e) residual audit (own residual.py logic + own D3 solver on every table)')
    tot=0
    for N,B,exp in ((4,30,3068),(5,30,20842),(6,24,39324)):
        R=residual_start(N,B)
        ok=0
        for W in R:
            t=solve(N,W)
            assert t is not None and d3(N,W,t); ok+=1
        say(f'  N={N} B={B}: start count {len(R)} (paper {exp}); own-solver D3 time for {ok}/{len(R)}; each table core W[:-1] lies in finite{N} domain: {all(max(W[:-1])<=B for W in R)}')
        assert len(R)==exp and ok==len(R); tot+=len(R)
    say('  total',tot,'(paper 63,234)'); assert tot==63234

# ---------- f) hostile family ----------
def sec_f():
    say('== f) §6 hostile family V=(1,w,w+1,2w-1,2w), t=1/2+1/(6w)')
    for Q in range(2,49):
        for w in (2*reduce(lcm,range(2,Q+1)),):
            V=(1,w,w+1,2*w-1,2*w); t=Fr(1,2)+Fr(1,6*w)
            assert t==Fr(3*w+1,6*w) and t.denominator==6*w
            assert d3(6,V,t) and [fd(v,t) for v in V]==[3*w+1 if False else 3*w-1,w,2*w-1,w+1,2*w]
            assert reduce(gcd,V)==1
            # no core seed with 2<=q<=Q at c=1, for every deleted row
            for b in V:
                U=[v for v in V if v!=b]
                assert w in U or 2*w in U
                if Q<=12:   # explicit enumeration of a/q
                    for q in range(2,Q+1):
                        assert not any(d3(6,U,Fr(a,q)) for a in range(1,q))
                else:       # w or 2w in U is divisible by every q<=Q, so a*v%q==0 -> fold 0
                    vv=w if w in U else 2*w
                    assert all(vv%q==0 for q in range(2,Q+1))
                # gcd escape: core gcd is 1
                assert reduce(gcd,U)==1
    say('  Q=2..48, w=2*lcm(2..Q): D3 passes at (3w+1)/(6w), folds (3w-1,w,2w-1,w+1,2w), den 6w; primitive; every one-row deletion keeps w or 2w, so no a/q (2<=q<=Q) is core-safe (explicit enumeration for Q<=12); core gcd 1: OK')
    w=442720643463713815200
    say(f'  paper example w={w}: lcm(1..48)={reduce(lcm,range(1,49))}, 2*lcm(2..48)={2*reduce(lcm,range(2,49))}; paper w == lcm(1..48): {w==reduce(lcm,range(1,49))}; w==2*lcm: {w==2*reduce(lcm,range(2,49))}')
    V=(1,w,w+1,2*w-1,2*w); t=Fr(3*w+1,6*w)
    assert d3(6,V,t)
    # sorted (P) and all single-deletion (F) fail
    Pk=[all(V[-k]*(6*G(6-k,a,b)-a-b)>=2*k*a*b for a in V[:-k] for b in V[:-k]) for k in (1,2)]
    Fb=[all(z*Ffee(6,x,b)+x*Ffee(6,z,b)<b*G(5,x,z) for x in [v for v in V if v!=b] for z in [v for v in V if v!=b]) for b in V]
    say(f'  paper example: D3 at (3w+1)/(6w) OK; sorted (P) k=1,2 holds: {Pk}; (F) for each deleted row: {Fb}')
    assert not any(Pk) and not any(Fb)

def sec_e2():
    say('== e2) residual column counts with own (P)/(F) code')
    for N,B,exp in ((4,30,[3068,1585,988,968]),(5,30,[20842,18022,13441,13101]),(6,24,[39324,32987,26847,26016])):
        R=residual_start(N,B); h=[len(R),0,0,0]
        for W in R:
            if any(W[-k]>=Tcut(N,W[:-k],k) for k in range(1,N) if 4*k<=N+2): continue
            h[1]+=1
            def Fok(b):
                U=[w for w in W if w!=b]
                return all(z*Ffee(N,x,b)+x*Ffee(N,z,b)<b*G(N-1,x,z) for x in U for z in U)
            if Fok(W[-1]): continue
            h[2]+=1
            if any(Fok(b) for b in W[:-1]): continue
            h[3]+=1
        say(f'  N={N}: {h} (paper {exp})'); assert h==exp

if __name__=='__main__':
    secs=sys.argv[1:] or ['a','b','c','d','e','e2','f']
    for s in secs: globals()['sec_'+s]()
    say('ALL REQUESTED SECTIONS PASS:',''.join(secs))
