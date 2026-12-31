#!/usr/bin/env python3
"""Independent Q162 arithmetic; Python stdlib only, no network, frozen inputs read-only."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, factorial, gcd
import csv, hashlib, sys, random, argparse, re
ROOT = Path(__file__).resolve().parent

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def verify_inputs():
    lines = (ROOT/'INPUT_SHA256SUMS').read_text(encoding='ascii').splitlines()
    for line in lines:
        h, p = line.split(None, 1)
        assert sha(ROOT/p) == h, p
    assert len(lines)==19
    return len(lines)

def bits(a): return abs(a).bit_length()
def ceil_log(a):
    assert a>=1
    return (a-1).bit_length()
def log_up(a, q=64):
    assert a>=1 and q>=1
    return F(ceil_log(a**q),q)
def floorf(x): return x.numerator//x.denominator
# Q139 envelope using exact rational constants; 3^5 < 2^8, 6^5 < 2^13.
LAM=F(8,5); C=2+LAM; D0=1+LAM
assert 3**5 < 2**8 and 6**5 < 2**13

def stages(m,B,R):
    assert m>=2 and B>=1 and 0<=R<=m
    a=m*(2**B-1); la=log_up(a)
    d=D0*(1+la)
    ell=F(0); out=[]
    for j in range(1,R+1):
        e0=ell; ell=C*ell+d
        # Active row only: first nonzero row has U=I, incl preceding zero rows.
        b=B if j==1 else floorf(la+e0)+1
        bu=floorf(ell)+1; ba=floorf(la+ell)+1
        out.append(dict(j=j,la=la,ell0=e0,ell=ell,b=b,T=2*b,w=m-j+1,
                        bu=bu,ba=ba,pu=b+bu,pa=b+ba,su=b+bu+1,sa=b+ba+1))
    assert ell==d*sum((C**i for i in range(R)),F(0))
    return la,ell,out

rows=[]
# Counts are bounds, not measurements. C_A, C_M, C_D, C_G multiply school-model terms.
# 'model' is a named parameter where implementation constants are not in the frozen source.
FIELDS=['id','source','domain','parameters','primitive','count_bound','operand_bits','raw_or_output_bits','cost_bound','status','notes']
def add(id,src,dom,params,primitive,count,ob,raw,cost,status='TEST',notes=''):
    rows.append([id,src,dom,params,primitive,str(count),str(ob),str(raw),str(cost),status,notes])
def term(n,b,c,p=1):
    return f'{n}*{c}*({b})'+(f'^{p}' if p!=1 else '')
def op(id,src,dom,params,kind,n,b,raw=None,status='TEST',notes='',ob=None):
    c,p={'add':('C_A',1),'cmp':('C_A',1),'mul':('C_M',2),'div':('C_D',2),'gcd':('C_G',3)}[kind]
    add(id,src,dom,params,kind,n,b if ob is None else ob,b if raw is None else raw,term(n,b,c,p),status,notes)

def fraction_op(id,src,dom,params,kind,n,bn1,bd1,bn2,bd2,status='TEST/model',notes=''):
    # Exact unreduced formula model; not a claim about Python's internal algorithm.
    # Bit lengths for product |x*y| <= 2^(bx+by)-1; sum may need 1 additional bit.
    if kind=='mul':
        p1,p2=bn1+bn2,bd1+bd2; B=max(p1,p2); muls=2; adds=0
    elif kind in ('add','sub'):
        p1,p2=max(bn1+bd2,bn2+bd1)+1,bd1+bd2; B=max(p1,p2); muls=3; adds=1
    else: raise ValueError(kind)
    mb=max(bn1,bd1,bn2,bd2)
    add(id+'.mul',src,dom,params,'Fraction raw mul',f'{n}*{muls}',f'({bn1},{bd1});({bn2},{bd2}); max={mb}',f'num<={p1}; den<={p2}',term(f'({n}*{muls})',mb,'C_M',2),status,notes)
    if adds: op(id+'.add',src,dom,params,'add',n,p1,p1,status,notes+' cross numerator add/sub')
    op(id+'.gcd',src,dom,params,'gcd',n,B,B,status,notes+' gcd(raw numerator, raw denominator)')
    op(id+'.reduce',src,dom,params,'div',f'({n}*2)',B,B,status,notes+' exact numerator and denominator divisions')
    add(id+'.impl',src,dom,params,'Fraction actual builtin',n,f'in=({bn1},{bd1});({bn2},{bd2})',f'model raw={B}',f'{n}*F_{kind}({bn1},{bd1},{bn2},{bd2})','TEST/parameter','CPython fractions implementation not pinned; F is actual full-call bound, alternative to model rows, not additive')


def boxes(M,G):
    for N,mod in [(6,M),(7,G)]:
        n=N-1;p=N-2;P=comb(n,2);K=mod.K;w=2*K+1; h1=p//2;h2=p-h1
        assert K==4
        src='tfn_sr.py:83-111; '+('m2_first.py:47-53' if N==6 else 'g7.py:33-38')
        dom=f'{N}.0a; positive distinct speeds; folded width <= {p}'; pars='L=max(1,max abs(u_i).bit_length()); d<=2^(L+1)-2'
        t1,t2=w**h1,w**h2; terminal=t1+t2; expanded=sum(w**i for i in range(1,h1+1))+sum(w**i for i in range(1,h2+1))
        id=f'{N}.0a';
        add(id+'.summary',src,dom,pars,'registered units',P*(terminal+t1),'not a bit cost','terminal sums + cross lookup','see component rows','TEST','Q159 units, not all primitive operations')
        add(id+'.terminal',src,dom,pars,'terminal residues',P*terminal,'L+1','L+1','count only','TEST',f'{P}*({t1}+{t2})')
        add(id+'.cross',src,dom,pars,'cross lookup',P*t1,'L+1','L+1','count only','TEST','early return visits prefix')
        op(id+'.d','tfn_sr.py:84',dom,pars,'add',P,'L+1')
        op(id+'.foldmod','tfn_sr.py:85',dom,pars,'div',P*2*p,'L+1',notes='two x%d evaluations per coordinate')
        op(id+'.foldsub','tfn_sr.py:85',dom,pars,'add',P*p,'L+1')
        op(id+'.foldmin','tfn_sr.py:85',dom,pars,'cmp',P*p,'L+1')
        add(id+'.set','tfn_sr.py:85',dom,pars,'set insert',P*p,'L+1','L+1',f'{P*p}*H_set(L+1,{p})','TEST/parameter','actual hash/probe/equality not pinned')
        add(id+'.sort','tfn_sr.py:85',dom,pars,'sort',P,'L+1','L+1',f'{P}*S_sort({p},L+1)','TEST/parameter','implementation not pinned; <=p items')
        op(id+'.zeroguard','tfn_sr.py:91',dom,pars,'cmp',P*p,'L+1')
        add(id+'.expansion','tfn_sr.py:96-103',dom,pars,'all prefix residues',P*expanded,'L+1','L+4','count only','TEST',f'per pair {expanded}, not terminal {terminal}; two parts')
        op(id+'.prefixmul','tfn_sr.py:100',dom,pars,'mul',P*expanded,'L+1','L+3',ob='3,L+1',notes='|t|<=4; |t*r|<2^(L+3)')
        op(id+'.prefixadd','tfn_sr.py:100',dom,pars,'add',P*expanded,'L+4','L+4',ob='L+1,L+3',notes='|v+t*r|<=5(d-1)<2^(L+4)')
        op(id+'.prefixmod','tfn_sr.py:100',dom,pars,'div',P*expanded,'L+4','L+1',ob='L+4,L+1')
        # z and t==0, flag OR, missing key tests, flag tests are bounded by constant-size controls.
        add(id+'.flags','tfn_sr.py:100,102,107-109',dom,pars,'fixed-width flag operations',P*(2*expanded+2*terminal+5*t1),2,2,f'{P*(2*expanded+2*terminal+5*t1)}*C_ctl','TEST','generous count for Boolean and bit flags; not interpreter instruction count')
        for kind in ('get','put'):
            add(id+'.build_'+kind,'tfn_sr.py:102',dom,pars,'dict '+kind,P*terminal,'L+1','L+1',f'{P*terminal}*H_{kind}(L+1,{t2})','TEST/parameter','each terminal residue does get then assignment, including duplicates')
        op(id+'.crossneg','tfn_sr.py:106',dom,pars,'add',P*t1,'L+1')
        op(id+'.crossmod','tfn_sr.py:106',dom,pars,'div',P*t1,'L+1')
        add(id+'.crossget','tfn_sr.py:106',dom,pars,'dict get',P*t1,'L+1','L+1',f'{P*t1}*H_get(L+1,{t2})','TEST/parameter','max table sizes fixed; dict implementation/probe bound not supplied')
        id=f'{N}.0b'; src='m2_first.py:56,59-78' if N==6 else 'g7.py:24-26,40-51';dom=f'{N}.0b; all pairs; hit count H_i<=J={w**p}'
        J=w**p; Q=P*J; ds=ceil_log(4*p)
        add(id+'.summary',src,dom,pars,'registered dot products',Q,'L+'+str(ds),'L+'+str(ds),'see component rows','TEST','7.0b may early exit; maxima assume all pairs')
        op(id+'.d',src,dom,pars,'add',P,'L+1')
        op(id+'.dotmul',src,dom,pars,'mul',Q*p,'L','L+2',ob='3,L',notes='L>=3 in valid positive distinct domain')
        op(id+'.dotadd',src,dom,pars,'add',Q*p,'L+'+str(ds),'L+'+str(ds),notes='includes sum starting from 0')
        op(id+'.dotmod',src,dom,pars,'div',Q,'L+'+str(ds),'L+1',ob='L+'+str(ds)+',L+1')
        op(id+'.dotzero',src,dom,pars,'cmp',Q,'L+1',notes='zero test')
        coeffs=[(-1)**(s%2)*comb(2*K,K+s) for s in range(-K,K+1)]; cmax=max(map(abs,coeffs)); D=4**K
        if N==6:
            assert all(M.C[s]==F(coeffs[s+K],D) for s in range(-K,K+1))
            add(id+'.init',src,dom,pars,'Fraction initialization',f'{P}+{Q}',1,1,f'({P}+{Q})*F_init(1,1)','TEST/parameter','tot=Fr(0) per pair and p=Fr(1) per hit; precomputed constants excluded')
            cn=max(bits(x.numerator) for x in M.C.values()); cd=max(bits(x.denominator) for x in M.C.values())
            for j in range(1,p+1):
                pn=bits(cmax**(j-1)); pd=bits(D**(j-1))
                fraction_op(id+f'.coef{j}',src,dom,pars,'mul',Q,pn,pd,cn,cd,notes=f'one coefficient multiplication at prefix j={j} per hit; <= {Q}')
            pn=bits(cmax**p); pd=bits(D**p); tn=bits(J*cmax**p); td=pd
            fraction_op(id+'.acc',src,dom,pars,'add',Q,tn,td,pn,pd,notes='reduced denominator divides 256^4; |scaled numerator|<=J*70^4; raw formula bounds')
            thn=bits(M.THR.numerator); thd=bits(M.THR.denominator)
            fraction_op(id+'.threshold',src,dom,pars,'sub',P,tn,td,thn,thd,notes='per-pair m-THR, THR exact frozen constant')
            tnb=max(tn+thd,thn+td)+1; tdb=td+thd
            op(id+'.sign',src,dom,pars,'cmp',P,max(tnb,tdb),status='TEST/model',notes='compare reduced Fraction to zero; conservative sign/comparison bound')
            add(id+'.signimpl',src,dom,pars,'Fraction compare builtin',P,f'({tnb},{tdb})','bool',f'{P}*F_cmp({tnb},{tdb},1,1)','TEST/parameter','alternative to .sign; actual implementation not pinned')
        else:
            assert all(G.CI[s]==coeffs[s+K] for s in range(-K,K+1))
            for j in range(1,p+1):
                b1=bits(cmax**(j-1));b2=bits(cmax)
                op(id+f'.coef{j}',src,dom,pars,'mul',Q,max(b1,b2),b1+b2,ob=f'{b1},{b2}',notes=f'actual product <= {bits(cmax**j)} bits; only hits')
            tn=bits(J*cmax**p); pn=bits(cmax**p)
            op(id+'.acc',src,dom,pars,'add',Q,tn,tn,ob=f'{tn},{pn}',notes='per-pair |mu|<=J*70^5')
            thn=bits(G.THR.numerator);thd=bits(G.THR.denominator); b=tn+thd
            op(id+'.thmul',src,dom,pars,'mul',P,max(tn,thd),b,status='TEST/model',ob=f'{tn},{thd}',notes='cross multiply mu*THR.denominator')
            op(id+'.thcmp',src,dom,pars,'cmp',P,max(b,thn),status='TEST/model',ob=f'{b},{thn}')
            add(id+'.thimpl',src,dom,pars,'Fraction compare builtin',P,f'{tn};({thn},{thd})','bool',f'{P}*F_cmp({tn},1,{thn},{thd})','TEST/parameter','alternative to .thmul+.thcmp')
        # Fixed coefficient map lookup. Fixed integer keys; implementation not supplied.
        add(id+'.coeff_lookup',src,dom,pars,'dict get/item',Q*p,'3','coefficient',f'{Q*p}*H_get(3,9)','TEST/parameter','hit-only; no hit implies zero coefficient operations')
        assert (P*(terminal+t1),Q)==({6:(2430,65610),7:(13365,885735)}[N])


def kernel(id,m,B,k,R,src,dom,status):
    assert 0<=R<=k<=m-1
    row_start=len(rows)
    la,ell,ss=stages(m,B,R); pars=f'm={m}; B={B}; k={k}; R={R}'; bu=floorf(ell)+1; ba=floorf(la+ell)+1
    if R==0: ba=B
    count=lambda fn: sum(fn(s) for s in ss)
    T=count(lambda s:s['T']); nd=count(lambda s:s['T']*(s['w']-1)); nu=nd*m; na=nd*k
    add(id+'.summary',src,dom,pars,'nonzero while passes',T,f'U<={bu}; A*U<={ba}',f'q<={max((s["b"] for s in ss),default=0)}','see component rows',status,f'log2alpha<={la}; log2mu<={ell}; R<=k; actual independent basis k=R')
    for s in ss:
        j=s['j']; b=s['b']; w=s['w']; t=s['T']; qid=id+f'.r{j}'; per=t*(w-1)
        op(qid+'.nz',src,dom,pars,'cmp',t*w,b,status=status,notes='while scan nonzero elements')
        op(qid+'.abs',src,dom,pars,'add',t*w,b,status=status,notes='abs via sign/negation upper bound')
        op(qid+'.min',src,dom,pars,'cmp',t*(w-1),b,status=status,notes='minimum nonzero abs')
        add(qid+'.swap',src,dom,pars,'pair swaps',t*(k+m),f'U<={s["bu"]}; A<={s["ba"]}','references',f'{t*(k+m)}*C_ref','TEST/parameter',f'{status}; even self swap; reference movement not integer arithmetic')
        op(qid+'.precheck',src,dom,pars,'cmp',per,b,status=status,notes='nonzero before q')
        op(qid+'.div',src,dom,pars,'div',per,b,b,status=status,notes='signed floor; |q|<=|numerator| since nonzero integer divisor; first row <=B bits')
        for mat,dim,be,pr,su in [('A',k,s['ba'],s['pa'],s['sa']),('U',m,s['bu'],s['pu'],s['su'])]:
            N=per*dim
            op(qid+'.'+mat+'mul',src,dom,pars,'mul',N,max(b,be),pr,status=status,ob=f'{b},{be}',notes=f'{mat} stored bound {be}; raw product bound {pr}')
            op(qid+'.'+mat+'sub',src,dom,pars,'add',N,max(be,pr),su,status=status,ob=f'{be},{pr}',notes=f'{mat} raw subtraction <= {su}; stored <= {be}')
        op(qid+'.postcheck',src,dom,pars,'cmp',per,b,status=status,notes='after each column reduction; current row remainder small')
    # Zero active rows cost one nz scan and any scan; all zero active coordinates, even with nonzero inactive prefix.
    op(id+'.zero_scan',src,dom,pars,'cmp',(k-R)*m,ba,status=status,notes='zero-active rows have one empty while scan; no q or swaps')
    op(id+'.any',src,dom,pars,'cmp',k*m,ba,status=status,notes='post-while any scan for each original row (incl zero rows)')
    nassert=(m-R)*k*m; prod=B+bu; accum=prod+ceil_log(m)
    op(id+'.assertmul',src,dom,pars,'mul',nassert,max(B,bu),prod,status=status,ob=f'{B},{bu}',notes='frozen original rows dot kernel columns; include dependent rows')
    op(id+'.assertadd',src,dom,pars,'add',nassert,accum,accum,status=status,notes='sum including initial 0')
    op(id+'.assertzero',src,dom,pars,'cmp',(m-R)*k,accum,status=status)
    add(id+'.ref',src,dom,pars,'initialization/output references',k*m+m*m+m*(m-R),'index fixed','references',f'{k*m+m*m+m*(m-R)}*C_ref','TEST/parameter',f'{status}; integer arithmetic model excludes allocation/interpreter overhead')
    op(id+'.identity',src,dom,pars,'cmp',m*m,max(1,bits(m-1)),status=status,notes='identity entries i==j; fixed index comparison')
    weights={c:0 for c in ('C_A','C_M','C_D','C_ref')}
    for row in rows[row_start:]:
        cost=row[8]
        match=re.fullmatch(r'(\d+)\*(C_A|C_M|C_D)\*\((\d+)\)(?:\^(\d+))?',cost)
        if match:
            n,c,b,p=match.groups(); weights[c]+=int(n)*int(b)**int(p or 1)
        else:
            match=re.fullmatch(r'(\d+)\*C_ref',cost)
            if match: weights['C_ref']+=int(match.group(1))
    return dict(m=m,B=B,k=k,R=R,log_alpha=str(la),log_U=str(ell),U=bu,A=ba,q=max((s['b'] for s in ss),default=0),passes=T,div=nd,U_mul=nu,A_mul=na,U_prod=max((s['pu'] for s in ss),default=0),A_prod=max((s['pa'] for s in ss),default=0),U_sub=max((s['su'] for s in ss),default=0),A_sub=max((s['sa'] for s in ss),default=0),assert_mul=nassert,assert_sum_bits=accum,**weights)


def variable_sites():
    specs=[('6','chain6_v7.py:264','UMN-r direction',3,4,'B_dir<=b_A+1'),('6','zrd4.py:74','x relation basis',3,4,'B_x<=L+(r-1)*b_A+ceil_log2(r!)'),('6','chain6_v7.py:277','x diagnostic reduced_relations',3,4,'B_x'),('6','chain6_v7.py:304','x rank-2 stress',2,2,'B_x'),('6','chain6_v7.py:377','x diagnostic lll34',3,4,'B_x'),('6','chain6_v7.py:503','C3 primitive descent c=b1/g',3,4,'B_c<=B_b1; guard: B_b1<=bitlen(130*L_A) for r=4, bitlen(30*L_A) for r=3'),('7','g2cl7.py:68','UMN-r direction',3,5,'B_dir<=b_A+1'),('7','zrd4.py:74','x relation basis',3,4,'B_x<=L+(r-1)*b_A+ceil_log2(r!)'),('7','g1.py:28','x rank-5 relation basis',5,5,'B_x<=L+4*b_A+ceil_log2(5!)'),('7','g2cl7.py:110','C3 descent b1',3,5,'guard: B_b1<=bitlen(c_r*L_A), c_3=42,c_4=182,c_5=336')]
    for N,src,label,lo,hi,dep in specs:
        for m in range(lo,hi+1):
            id=f'{N}.var.{src.split(":")[1]}.m{m}'; dom=label; a=log_up(m); pars=f'k=R=1; m=r={m}; B=actual max input magnitude bits>=1; {dep}'
            # Affine upper bound for variable B: log(alpha) < B + log_up(m).
            u=f'floor((13/5)*(1+B+{a}))+1'; v=f'floor(B+{a}+(13/5)*(1+B+{a}))+1'; cnt=f'(2*B*{m-1})'; st='TEST/conditional input-size'
            add(id+'.summary',src,dom,pars,'nonzero passes','2*B',f'U<={u}; A<={v}; q<=B','see rows','see rows',st,'A*U for k=1; initial active row <=B throughout')
            op(id+'.div',src,dom,pars,'div',cnt,'B','B',st)
            for mat,b,dim in [('U',u,m),('A',v,1)]:
                op(id+'.'+mat+'mul',src,dom,pars,'mul',f'{cnt}*{dim}',f'max(B,{b})',f'B+({b})',st,ob=f'B,{b}')
                op(id+'.'+mat+'sub',src,dom,pars,'add',f'{cnt}*{dim}',f'B+({b})',f'B+({b})+1',st)
            op(id+'.scan',src,dom,pars,'cmp',f'2*B*{5*m-3}+{m}','B',status=st,notes='nz, abs/min (abs cost bounded by C_A), pre/post and any; conservative combined linear cost')
            add(id+'.swap',src,dom,pars,'pair swaps',f'2*B*{m+1}',f'U<={u}; A<={v}','references',f'2*B*{m+1}*C_ref','TEST/parameter',st)
            nm=m*(m-1); bs=f'B+({u})+{ceil_log(m)}'
            op(id+'.assertmul',src,dom,pars,'mul',nm,f'max(B,{u})',f'B+({u})',st)
            op(id+'.assertadd',src,dom,pars,'add',nm,bs,bs,st)
            op(id+'.assertzero',src,dom,pars,'cmp',m-1,bs,status=st)
            op(id+'.identity',src,dom,pars,'cmp',m*m,max(1,bits(m-1)),status=st,notes='identity entries i==j; fixed index comparison')
            add(id+'.ref',src,dom,pars,'initialization/output references',m+m*m+m*(m-1),'fixed','references',f'{m+m*m+m*(m-1)}*C_ref','TEST/parameter',st)


def traced_kernel(A0,m):
    # Independent execution trace of the exact column algorithm. No monkeypatching frozen sources.
    k=len(A0); A=[list(r) for r in A0]; U=[[int(i==j) for j in range(m)] for i in range(m)]; pc=0
    B0=max((bits(z) for r in A0 for z in r),default=0); B=max(1,B0)
    maxU=1; maxA=B0; maxq=0; maxpU=maxpA=maxsU=maxsA=0; passes=divs=zero=0; signs=[]; stages_seen=[]
    for r in range(k):
        if pc==m: break
        nz=[j for j in range(pc,m) if A[r][j]]
        if not nz: zero+=1; continue
        p1=A[r][min(nz,key=lambda j:abs(A[r][j]))]; signs.append(p1); t=0; a=max(abs(z) for z in A[r][pc:]); qmax=0
        while True:
            nz=[j for j in range(pc,m) if A[r][j]]
            assert nz
            p=min(nz,key=lambda j:abs(A[r][j])); t+=1; passes+=1
            for mat in (A,U):
                for v in mat: v[pc],v[p]=v[p],v[pc]
            for j in range(pc+1,m):
                if A[r][j]:
                    q=A[r][j]//A[r][pc]; divs+=1; qmax=max(qmax,bits(q)); maxq=max(maxq,bits(q)); assert abs(q)<=a
                    for mat in (A,U):
                        for v in mat:
                            p_=q*v[pc]; s_=v[j]-p_; v[j]=s_
                            if mat is A: maxpA=max(maxpA,bits(p_)); maxsA=max(maxsA,bits(s_)); maxA=max(maxA,bits(s_))
                            else: maxpU=max(maxpU,bits(p_)); maxsU=max(maxsU,bits(s_)); maxU=max(maxU,bits(s_))
            assert all(A[i][j]==sum(A0[i][c]*U[c][j] for c in range(m)) for i in range(k) for j in range(m))
            if all(z==0 for z in A[r][pc+1:]): break
        assert t<=2*bits(p1)
        stages_seen.append((t,bits(p1),qmax)); pc+=1
    ker=[[U[i][j] for i in range(m)] for j in range(pc,m)]
    assert all(sum(a*b for a,b in zip(v,z))==0 for v in A0 for z in ker)
    la,ell,ss=stages(m,B,pc)
    assert maxU<=floorf(ell)+1 and maxA<=floorf(la+ell)+1
    assert passes<=sum(s['T'] for s in ss) and divs<=sum(s['T']*(s['w']-1) for s in ss)
    assert maxq<=max((s['b'] for s in ss),default=0)
    for observed,s in zip(stages_seen,ss): assert observed[0]<=s['T'] and observed[1]<=s['b'] and observed[2]<=s['b']
    for x,key in [(maxpU,'pu'),(maxpA,'pa'),(maxsU,'su'),(maxsA,'sa')]: assert x<=max((s[key] for s in ss),default=0)
    return ker,dict(B=B,R=pc,zero=zero,negative=sum(p<0 for p in signs),passes=passes,divs=divs,U=maxU,A=maxA,q=maxq,Uprod=maxpU,Aprod=maxpA)


def replay(M,G):
    out=[]; rng=random.Random(162)
    # Enumerate full prefix and terminal size independently; compare actual frozen entry on sample inputs.
    for N,mod in [(6,M),(7,G)]:
        p=N-2; n=N-1; w=range(-4,5); u=list(range(1,n+1)); pc=comb(n,2)
        h1=p//2;h2=p-h1
        tc=sum(1 for _ in product(w,repeat=h1))+sum(1 for _ in product(w,repeat=h2))
        ec=sum(sum(1 for _ in product(w,repeat=j)) for h in (h1,h2) for j in range(1,h+1))
        J=sum(1 for _ in product(w,repeat=p)); assert tc==9**h1+9**h2 and J==9**p
        # Complete all pairs even where the real caller would short-circuit.
        good=[]; fails=[]; pair_values=[]; hits=0; candidates=0; ck=0
        coeff={s:(-1)**(s%2)*comb(8,4+s) for s in w}; den=256**p
        for i,j in combinations(range(n),2):
            d=u[i]+u[j]; vs=[v for l,v in enumerate(u) if l!=j]; folded=sorted(set(min(v%d,(-v)%d) for v in vs))
            dd,fr=mod.SR.fold(u,i,j); assert (d,folded)==(dd,fr)
            rel=any(any(y) and sum(a*b for a,b in zip(y,folded))%d==0 for y in product(w,repeat=len(folded)))
            assert mod.SR.has_relation(folded,d,4)==rel; good.append(rel)
            tot=0
            for y in product(w,repeat=p):
                candidates+=1
                if sum(a*b for a,b in zip(y,vs))%d==0:
                    hits+=1; z=1
                    for a in y: z*=coeff[a]
                    tot+=z
            if N==6:
                assert mod.mu(u,i,j)==(d,F(tot,den)); fails.append(F(tot,den)<=mod.THR)
            else: fails.append(tot<=mod.THR)
            pair_values.append((i,j,tot)); ck+=1
        assert ck==pc and candidates==pc*J
        assert (mod.entry(u)[0] if N==6 else mod.entry(u))==all(good)
        assert (mod.d_all_fail(u)[0] if N==6 else mod.d_fails_all(u))==all(fails)
        # Actual frozen source line trace: same candidate/hit counting units. No source edits.
        seen={'candidates':0,'hits':0,'pairs':[]}
        target=mod.mu.__code__ if N==6 else mod.d_fails_all.__code__
        def trace_dot(frame,event,arg):
            if frame.f_code is not target: return None
            if event=='line':
                line=frame.f_lineno
                if line==(64 if N==6 else 46): seen['candidates']+=1
                if line==(65 if N==6 else 47): seen['hits']+=1
                if line==(69 if N==6 else 50):
                    loc=frame.f_locals
                    val=int(loc['tot']*den) if N==6 else loc['mu']
                    seen['pairs'].append((loc['i'],loc['j'],val))
            return trace_dot
        sys.settrace(trace_dot)
        try: result=mod.d_all_fail(u)[0] if N==6 else mod.d_fails_all(u)
        finally: sys.settrace(None)
        assert result and seen['pairs']==pair_values and seen['candidates']==candidates and seen['hits']==hits
        out.append([f'box{N}',f'pairs={pc}; terminal/pair={tc}; prefix/pair={ec}; candidate={candidates}; sample_hits={hits}; u={u}','TEST; all frozen d pairs traced, candidate and hit counts/values equal independent enumeration'])
        # Max-width folded example, no nonzero balanced-base-9 relation: all cross queries visited.
        u2=[9**j for j in range(p)]+[100000-9**(p-1)]
        d,fr=mod.SR.fold(u2,p-1,p); assert d==100000 and fr==[9**j for j in range(p)]
        trace_counts={'prefix':0,'terminal':0,'cross':0}; last_line={}
        def trace_fold(frame,event,arg):
            if frame.f_code.co_filename!=mod.SR.__file__ or frame.f_code.co_name not in ('sums','has_relation'): return None
            if event=='line':
                ln=frame.f_lineno
                if frame.f_code.co_name=='sums':
                    if ln==100 and last_line.get(id(frame))==99: trace_counts['prefix']+=9*len(frame.f_locals['vals'])
                    elif ln==102: trace_counts['terminal']+=1
                elif ln==106: trace_counts['cross']+=1
                last_line[id(frame)]=ln
            return trace_fold
        sys.settrace(trace_fold)
        try: result=mod.SR.has_relation(fr,d,4)
        finally: sys.settrace(None)
        assert not result and trace_counts=={'prefix':ec,'terminal':tc,'cross':9**h1}
        out.append([f'fold{N}',f'u={u2}; d={d}; {trace_counts}','TEST; frozen fold+has_relation single max-width pair, no early hit; exact same counting units'])
    # Directed inputs include signed pivots, rank-deficient, all-zero and axis input; compare both frozen kernels.
    for label,fun,m in [('CL6',M.int_kernel,5),('CL7',G.int_kernel,6)]:
        groups=[]
        for k in range(1,m):
            groups += [(f'zero-k{k}',[[0]*m for _ in range(k)]),
                       (f'axis-k{k}',[[(-31 if j%2==0 else 31) if i==j else 0 for i in range(m)] for j in range(k)]),
                       (f'dependent-k{k}',[[-31,30]+[0]*(m-2) for _ in range(k)])]
            if k>1: groups.append((f'leadingzero-k{k}',[[0]*m]+[[rng.randint(-31,31) for _ in range(m)] for _ in range(k-1)]))
            for t in range(24): groups.append((f'B5-k{k}-{t}',[[rng.randint(-31,31) for _ in range(m)] for _ in range(k)]))
        maxs={}; cnt=0; neg=zero=0; ranks=set()
        for name,A in groups:
            K,stats=traced_kernel(A,m); assert K==fun(A,m); cnt+=1; neg+=stats['negative'];zero+=stats['zero'];ranks.add(stats['R'])
            for key in ('passes','divs','U','A','q','Uprod','Aprod'): maxs[key]=max(maxs.get(key,0),stats[key])
        assert ranks==set(range(m)) and neg and zero
        out.append([label,f'calls={cnt}; zero_rows={zero}; negative_pivots={neg}; R={sorted(ranks)}; max={maxs}','TEST; frozen output exact match; all envelope assertions pass; direct, not full chain'])
    for m in range(2,6):
        for B in (1,5,17,30,64):
            for t in range(6):
                A=[[rng.randint(-(2**B-1),2**B-1) for _ in range(m)]]
                K,stats=traced_kernel(A,m); assert K==M.int_kernel(A,m)
    out.append(['variable single row','m=2..5; B=1,5,17,30,64; 120 calls','TEST; frozen output exact match; no full-chain replay'])
    return out


def tsv(path,header,data):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header);w.writerows(data)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--kernel',nargs=4,type=int,metavar=('M','B','K','R'));args=ap.parse_args()
    count=verify_inputs()
    if args.kernel:
        m,B,k,R=args.kernel
        print(kernel('custom',m,B,k,R,'m2_first.py:127-160 / g7.py:83-105','custom envelope','TEST/conditional'))
        return
    sys.path.insert(0,str(ROOT/'inputs/src/frozen_q058'))
    import m2_first as M, g7 as G
    boxes(M,G)
    summary=[]
    for N,m,ks,src in [(6,5,4,'m2_first.py:127-160; chain6_v7.py:526,540'),(7,6,5,'g7.py:83-105; dispatch7.py:40; g2cl7.py:137; g7.py:172; threefcl7.py:38')]:
        for k in range(ks+1):
            for R in range(k+1):
                dom=('fixed lift actual shape' if 1<=k<ks and R==k else 'directed envelope only; not real lift call')
                if k==ks: dom='requested maximum envelope (single deletion means not live call)'
                id=f'{N}.kernel.k{k}.R{R}'
                summary.append(kernel(id,m,5,k,R,src,dom,'TEST/candidate B=5 height lemma pending signature'))
    variable_sites()
    assert len({r[0] for r in rows})==len(rows)
    tsv(ROOT/'bounds.tsv',FIELDS,rows)
    tsv(ROOT/'kernel_summary.tsv',list(summary[0]),[list(s.values()) for s in summary])
    tsv(ROOT/'replay.tsv',['scope','counts','status'],replay(M,G))
    print(f'inputs verified: {count}; rows: {len(rows)}; bounds.tsv SHA256: {sha(ROOT/"bounds.tsv")}')
    for s in summary:
        if s['k']==s['R'] and s['k'] in (3,4,5): print(s)
    print((ROOT/'replay.tsv').read_text())

if __name__=='__main__': main()
