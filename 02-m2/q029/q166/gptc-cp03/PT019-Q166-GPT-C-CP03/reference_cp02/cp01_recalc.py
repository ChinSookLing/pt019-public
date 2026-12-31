"""Q166 GPT-C independent candidate arithmetic bounds; Python stdlib only.
Run from any directory: python3 -I -S -B recalc.py
See PT019-Q166-GPT-C.md for exact meaning and limitations.
"""
from pathlib import Path
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import factorial, gcd
import csv, hashlib, json, sys, zipfile, random
ROOT=Path(__file__).resolve().parent
IN=ROOT/'inputs'
sys.dont_write_bytecode=True
if hasattr(sys,'set_int_max_str_digits'): sys.set_int_max_str_digits(0)

def verify():
    count=0
    for line in (ROOT/'INPUT_SHA256SUMS').read_text().splitlines():
        digest,name=line.split(maxsplit=1); name=name.lstrip('*')
        assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
        count+=1
    with zipfile.ZipFile(next((IN/'a49/zip').glob('*.zip'))) as z:
        for name in ('selector.py','lattice.py','poly45.py','finite.json','Q109-NOTE.txt'):
            matches=[x for x in z.namelist() if x.split('/')[-1]==name]
            assert len(matches)==1 and z.read(matches[0])==(IN/'a49'/name).read_bytes(),name
    for line in (ROOT/'SUPPLEMENTAL_SHA256SUMS').read_text().splitlines():
        digest,name=line.split(maxsplit=1); assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    assert hashlib.sha256((ROOT/'supplemental/q162/m2_first.py').read_bytes()).hexdigest()=='ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39'
    assert 'ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39' in (IN/'src/cl6/chain6_v8.py').read_text()
    return count

class P:
    def __init__(self,*c): self.c=tuple(c)
    @staticmethod
    def of(x): return x if isinstance(x,P) else P(x)
    def __add__(self,o):
        o=P.of(o); n=max(len(self.c),len(o.c)); return P(*(self[i]+o[i] for i in range(n)))
    __radd__=__add__
    def __getitem__(self,i): return self.c[i] if i<len(self.c) else 0
    def __mul__(self,o):
        o=P.of(o); c=[0]*(len(self.c)+len(o.c)-1)
        for i,x in enumerate(self.c):
            for j,y in enumerate(o.c): c[i+j]+=x*y
        return P(*c)
    __rmul__=__mul__
    def __pow__(self,n):
        p=P(1)
        for _ in range(n): p=p*self
        return p
    def __sub__(self,o): return self+P.of(o)*(-1)
    def __call__(self,b): return sum(x*b**i for i,x in enumerate(self.c))
    def __str__(self): return '+'.join(str(x)+(f'*b^{i}' if i>1 else '*b' if i==1 else '') for i,x in enumerate(self.c) if x) or '0'
    def max(self,o):
        o=P.of(o); return P(*(max(self[i],o[i]) for i in range(max(len(self.c),len(o.c)))))
B=P(0,1)
def mx(*xs):
    p=P(0)
    for x in xs:p=p.max(x)
    return p

def add(h):return h+1
def mul(h):return (h+1)**2
def gc(h):return (2*h+3)*mul(h)  # signed Euclid conservative; Q160 uses +1 for nonnegative gcd

def phi(h):return 32*h**3+112*h**2+132*h+52
# Extra factor covers round, floor, modulo, F(F,F), small exponent, conversions.
# Rational slot is a source expression primitive, NOT an observed CPython instruction.
def psi(h):return 4*phi(2*h+4)

def dot_h(h,k):return 2*k*h+(k-1).bit_length()+1

def gso_h(h,r):
    for i in range(r):
        for _ in range(i):h=16*(h+1)
        h=16*(h+1)
    return h

def project_h(h,r):
    for _ in range(r):h=32*(h+1)
    return h

ROWS=[]; CALLS=[]; TOTAL={}; STAGES={}; branch=''; stage=''
def put(loc,unit,n,h,kind,detail='',status='TEST/candidate'):
    n=P.of(n); h=P.of(h)
    if kind=='A':one=add(h); raw=h+1
    elif kind=='M':one=mul(h); raw=2*h+1
    elif kind=='G':one=gc(h); raw=h
    elif kind=='F':one=psi(h); raw=4*h+9
    elif kind=='S': # isqrt: binary search using <=h+2 steps, each <=2 multiplications/adds/comparisons
        one=(h+2)*(2*mul(2*h+2)+8*add(2*h+2)); raw=2*h+2
    elif kind=='BIT':one=add(h); raw=h+1
    else:raise ValueError(kind)
    cost=n*one; TOTAL[branch]=TOTAL.get(branch,P(0))+cost
    STAGES[branch,stage]=STAGES.get((branch,stage),P(0))+cost
    ROWS.append((branch,stage,loc,unit,str(n),str(h),str(raw),kind,str(one),str(cost),str(cost[0]),str(cost-cost[0]),status,detail))

def call(loc,name,r=0,n=1,detail=''):
    CALLS.append((branch,stage,loc,name,str(r),str(n),detail))

def slots(loc,n,h,detail=''):put(loc,'rational scalar slots',n,h,'F',detail)
def ints(loc,na,nm,h,detail=''):
    if na:put(loc,'integer add/sub/compare',na,h,'A',detail)
    if nm:put(loc,'integer mul/div/mod',nm,h,'M',detail)

def small(loc,h,n=40):
    # Generic fixed expression block: each scalar step <=2H+1.
    H=(2**n)*(h+1)
    slots(loc,n,H,'fixed expression block; sequential doubling envelope')
    return H

def egcd_group(h,n,loc):
    # h is initial abs operand width, signed floors allowed. quotient products <= 3^T*2^h.
    T=2*h+3; H=6*h+12
    call(loc,'egcd',0,n,'divmod loops per invocation <=2h+3')
    put(loc,'egcd divmod+2 multiplications (divmod charged twice)',n*4*T+3*n,H,'M')
    put(loc,'egcd 2 subtracts and checks',n*(4*T+4),H,'A')
    return H

def bez(h,k,loc):
    call(loc,'bezout',k)
    C=egcd_group(h,k,loc+' -> lattice:22-29')
    H=k*C+2
    ints('lattice:32-38',k*k,k*(k-1)//2,H,'coefficient updates; signed gcd')
    return H

def affine(h,n,r,loc,kernel=False):
    if kernel:call(loc,'kernel',n,1,f'{r} rows')
    call(loc,'affine_integer',n,1,f'{r} rows, at most {n} active columns')
    H=mx(h,2)
    for j in range(r):
        k=n-j; W=2*H+5
        C=bez(W,k,'lattice:48')
        egcd_group(W,k-1,'lattice:64')
        # combine point and basis: bound coefficient products across <=k-1 eliminations
        nextH=128*(H+2)
        ints('lattice:43-68',500,500,nextH,'per independent row: weights, want, point, two column combinations; excludes EGCD loops')
        H=nextH
    return H

def gso(h,r,a,loc,n=1):
    H=gso_h(h,r)
    call(loc,'gso',r,n)
    # dot: <=2a, ratio 1; sub <=2a; squared norm <=2a
    slots('lattice:76-86',P.of(n)*((4*a+3)*r*(r-1)//2+(2*a+3)*r),H,'includes scalar conversions; independent vectors')
    return H

def project(h,r,a,loc,n=1):
    H=project_h(h,r)
    call(loc,'project',r,n)
    slots('lattice:89-92',P.of(n)*r*(6*a+4),H,'two dot products, division and vector subtraction per normal')
    return H

def image(h,r,k,loc):
    call(loc,'image_basis',r,1,f'{k} normals; {r-k} output rank')
    O=gso(h,k,5,'lattice:97')
    J=project(mx(O,h),k,5,'lattice:98',r)
    L=5*r*J+2; H=L+J+2
    put('lattice:99','lcm gcd',5*r,L,'G')
    ints('lattice:99-100',5*r,5*r*3,H,'lcm mul/div; scaling rational entries')
    slots('lattice:99-100',2*5*r,H,'Fraction conversions and clearing denominators')
    for j in range(r*(r-1)//2):
        T=2*H+3; W=8*H+20
        put('lattice:110-113','paired Euclid iterations',T,H,'A','per potential pivot pair')
        put('lattice:111-113','floor divide plus 10 products',11*T,W,'M')
        put('lattice:112-113','10 subtractions + checks',12*T,W,'A')
        H=W
    ints('lattice:102-115',100,0,H,'pivot search, loop/zero comparisons')
    slots('lattice:115',5*(r-k),mx(H,L),'construct projected entries')
    return mx(H,L)

def lll(h,r,a,loc):
    call(loc,'lll',r)
    if r<2:return h
    # scale all rows by product of denominators; scaling is analytical only.
    D=r*a*h+1; H=D+h+1; T=2*H+(a-1).bit_length()+1
    S=3*T*(r*(r-1)//2); I=2*S+r-1
    call('lattice:124','LLL iterations',r,I,'2*swap bound+r-1')
    call('lattice:133-135','LLL swaps',r,S)
    call('lattice:125-129','LLL size reductions',r,(r-1)*I)
    B0=r*T+3; V=B0+(r-1)*(r*T+B0+4)
    C=V+(r-1)*H+factorial(r).bit_length()+2
    lift=C+h+(r-1).bit_length()+1
    row=mx(V,D)
    G=gso(row,r,a,'lattice:122,129,135',1+r*I)
    J=mx(8*(G+1),lift+V+3)
    slots('lattice:125-136',(r-1)*I*(2*a+4)+8*I,J,'round, rational row updates, Lovasz arithmetic/comparison')
    ints('lattice:128,133-136',((r-1)*a+6)*I,(r-1)*a*I,J,'integer lift row updates and loop checks')
    # Final all rows size reduced, and lifts from initial rows via minors.
    C0=B0+(r-1)*H+factorial(r).bit_length()+2
    return mx(B0,D,C0+h+(r-1).bit_length()+1)

SVP={2:12,3:65,4:396}
def svp(h,r,a,loc):
    call(loc,'shortest_coeff',r)
    G=gso(h,r,a,'lattice:142'); C=G+10
    J=256*(G+C+1); nodes=SVP[r]+1
    call('lattice:147-165','SVP visit nodes',r,nodes,'Q070 node cap plus root (conservative)')
    slots('lattice:147-163',100*nodes,J,'per node incl edge to it; radius, center, comparisons, squared term')
    put('lattice:158','isqrt',nodes,2*J+2,'S','abstract binary-search bound, not CPython implementation timing')
    ints('lattice:158-163',16*nodes,6*nodes,2*J+2,'integer floor/ceil endpoints and loop control')
    return C

def hkz(h,r,a,loc):
    call(loc,'hkz',r)
    H=lll(h,r,a,'lattice:170')
    if r<2:return H
    C=svp(H,r,a,'lattice:173')
    W=bez(C,r,'lattice:174')
    K=affine(W,r,1,'lattice:176',True)
    X=mx(C,K); Z=r*(X+H)+4
    slots('lattice:177-178',4*r*r*a,Z,'change-of-basis combos, both projected rows and lifts')
    J=project(Z,1,a,'lattice:179',r-1)
    R=hkz(J,r-1,a,'lattice:179')
    out=128*(mx(R,Z)+1)
    slots('lattice:181-188',(r-1)*(4*a*(r-1)+8*a+10),out,'recombine original and lifts, round, size reduce')
    return out

def dual(h,r,a,loc):
    call(loc,'dual',r)
    H=16*(h+1)
    for _ in range(r):H=8*(H+1)
    H=16*(H+1)
    slots('lattice:195-205',2*a*r*r+2*r*r+4*r*r*(r-1)+2*a*r*r+10*r,H,'Gram, pivot normalize, eliminate, final combo')
    return H

def centred(h,loc):
    call(loc,'centred',1)
    H=dot_h(h,5)
    slots('selector:57-58',20,H)
    K=affine(mx(H,h),5,1,'selector:59')
    J=2*mx(K,h)+2;slots('selector:60',10,J)
    return J

def grid(h,k,ds,loc):
    call(loc,'centre_grid',k)
    N=sum(d**k for d in ds); hits=sum(d//2 for d in ds)
    call('selector:92','grid candidates',k,N,loc)
    call('selector:94','grid column visits',k,5*N,loc)
    call('selector:100','grid improving candidates',k,hits,loc+' strict integer min_residue increase')
    slots('selector:88-90',4*len(ds),16,'skip margin: fixed denominator')
    put('selector:91','reduce base entries mod d',5*k*len(ds),mx(h,5),'M',loc)
    ints('selector:92-99',5*N*(k+6)+4*N+hits,5*N*(k+5)+N+len(ds)+hits,20,'fixed d<=24, residues and best denominator <=144; includes d//2 in candidate, skip and hit')
    ints('selector:100',5*k*hits,5*k*hits,h+10,'combo on original integer base')
    slots('selector:100',8*hits,h+10,'new best and centre constructors')
    return h+10

def time_at(h,r,k,loc):
    call(loc,'time_at',r,1,f'{k} normals')
    O=gso(h,k+1,5,'selector:64'); T=project(mx(O,h),k+1,5,'selector:65')
    call('selector:66','nearest',r)
    G=gso(h,r,5,'lattice:209'); J=project_h(mx(G,T,h),r)
    slots('lattice:210-213',r*26+10,J,'dot, ratio, rounding, residual and final subtraction')
    call('selector:67','lift_projection',5)
    J=32*(J+1);slots('lattice:216-220',32,J,'dot, vector sub, integer check and conversion')
    J=32*(J+1);slots('selector:67-68',40,J,'subtract lift; two dots; ratio and mod 1')
    return J

DS=(2,6,4,12,11,10,9,8,7,5,3)
BRANCHES=('finite','rank4','rank3-Z14','middle-babai','rank3','rank2','rank1','plane-middle-prefix','plane-low-prefix')

def finite_meta():
    raw=(IN/'a49/finite.json').read_bytes(); d=json.loads(raw)
    times=[F(*x) for x in d['times']]; masks={int(k):int(v,16) for k,v in d['masks'].items()}
    N=len(times); assert N==9789 and len(masks)==146 and max(masks)==146 and set(masks)==set(range(1,147))
    assert all(0<t<1 for t in times) and max(t.denominator for t in times)==876
    assert all(0<m<1<<N for m in masks.values()); assert max(m.bit_length() for m in masks.values())==N
    return dict(bytes=len(raw),times=N,masks=len(masks),mask_bits=max(m.bit_length() for m in masks.values()),hex_digits=sum(len(v) for v in d['masks'].values()),max_hex_digits=max(len(v) for v in d['masks'].values()),max_raw=max(max(x) for x in d['times']),max_denominator=max(t.denominator for t in times),min_mask_bits=min(m.bit_length() for m in masks.values()))

def normalize(h):
    call('selector:182-193','select',5)
    put('selector:186','gcd five arguments',5,h,'G','success input, absolute gcd')
    ints('selector:184-192',100,5,h+3,'validation, abs, set keys, padding<=5 trials, sort<=25 comparisons; hash costs in separate gap')
    ints('selector:193',6,5,2*h+4,'dot U,U and branch threshold')

def safe(h,d,loc,rows=5,n=1,twice=False):
    call(loc,'closed_integer_check',rows,n)
    ints(loc,n*(rows*6+3),n*rows*(5 if twice else 3),h+d+4,'safe: 1 product/mod; wrapper: 2 repeated product/mod; final factor 6')

def run_branch(br,meta):
    global branch,stage
    branch=br;stage='select-prefix';normalize(B+3)  # raw max width b or <=b+3 after padding
    h=B+3
    if br=='finite':
        stage='finite';call('selector:193','short_input',5)
        call('selector:45','finite_table(cache hit)',0)
        ints('selector:46-48',5*146,0,8,'conservative linear-search comparisons; actual dict probes/hash outside arithmetic model')
        put('selector:48','mask intersection AND',4,meta['mask_bits'],'BIT','fixed mask width')
        put('selector:51','negate, AND, bit_length',3,meta['mask_bits'],'BIT','negative mask uses signed bit representation')
        ints('selector:51-52',1,0,14,'index subtraction, list access separately')
        slots('selector:52',1,10,'raw table integers <=876')
        D=P(10)
    else:
        stage='geometry-common';call('selector:193','geometric',5)
        rel=affine(h,5,1,'selector:154',True)
        bezH=bez(h,5,'selector:155')
        H=hkz(rel,4,5,'selector:156')
        slots('selector:157-162',15,16*(H+1),'Z norm and branch tests')
        if br=='rank4':
            stage='rank4'; gamma=dual(H,4,5,'selector:160');time_at(mx(h,bezH,gamma),4,0,'selector:160')
        elif br=='rank3-Z14':
            stage='rank3-Z14'; X=image(mx(rel,3),4,1,'selector:164'); Y=hkz(X,3,5,'selector:165')
            slots('selector:166',16,16*(Y+1)); C=centred(P(3),'selector:167'); G=dual(Y,3,5,'selector:167')
            time_at(mx(h,bezH,G,C,3),3,1,'selector:167')
        elif br.startswith('middle') or br=='plane-middle-prefix':
            stage='middle';slots('selector:168',16,32,'dot HALF,z and round; Z<=13')
            C=affine(P(6),5,1,'selector:168');slots('selector:169',10,2*(C+1))
            X=image(mx(rel,3),4,1,'selector:170'); Y=lll(X,3,5,'selector:171'); G=dual(Y,3,5,'selector:172'); J=gso(G,3,5,'selector:173')
            slots('selector:174',15,16*(J+1))
            if br=='middle-babai':time_at(mx(h,bezH,G,C,3),3,1,'selector:175')
            else:
                call('selector:176','lift_projection',5);X=32*(mx(h,bezH,G)+1);slots('lattice:216-220',32,X)
                call('selector:177','reduced_plane',2); X=lll(X,2,5,'selector:116');slots('selector:118,178',40,32*(X+1))
                call('selector:179','plane_time HANDOFF',2);return
        else:
            stage='low-common';call('selector:162','low_relation',4);call('selector:123','first_center',5)
            # maximum branch includes centred, other case fixed third fractions
            C=centred(P(4),'selector:73 or 75');slots('selector:71-82',35,mx(C,16))
            X=image(mx(rel,3),4,1,'selector:124'); Y=hkz(X,3,5,'selector:125');slots('selector:126-127',45,128*(mx(Y,C)+1))
            if br=='rank3':
                stage='rank3';G=dual(Y,3,5,'selector:128');time_at(mx(h,bezH,G,C,3),3,1,'selector:128')
            else:
                stage='low-G1';slots('selector:129-130',30,64*(Y+1),'z2 creation; successful assert ||z2||^2<=37, so bitlen<=3')
                W=affine(P(3),5,2,'selector:133',True);W=lll(W,3,5,'selector:134');C=grid(W,3,DS,'selector:135')
                X=image(mx(rel,3),4,2,'selector:138');Y=hkz(X,2,5,'selector:139');slots('selector:140',20,64*(mx(Y,C)+1))
                if br=='rank2':
                    stage='rank2';G=dual(Y,2,5,'selector:141');time_at(mx(h,bezH,G,C,3),2,2,'selector:141')
                else:
                    stage='low-G2G3';W=affine(mx(Y,3),5,3,'selector:143',True);call('selector:143','reduced_plane',2);W=lll(W,2,5,'selector:116');slots('selector:118',40,32*(W+1))
                    C=grid(W,2,DS,'selector:144');C=mx(C,grid(W,2,range(13,25),'selector:146'));slots('selector:147',20,64*(mx(C,W,h)+1))
                    if br=='plane-low-prefix':call('selector:150','plane_time HANDOFF',2);return
                    X=image(mx(rel,Y,3),4,3,'selector:148'); G=dual(X,1,5,'selector:149');time_at(mx(h,bezH,G,C,Y),1,3,'selector:149')
        D=2*h+8 # Q157: 24||U||^2 <= 120*2^(2h); normalized output
    stage='scale-and-check';slots('selector:194',1,mx(D,h)+3,'scale recovery; b is raw upper bound for this polynomial, h includes padded width')
    # g may grow with raw input. normalized U <= max(original,5), g <= original magnitude.
    D=D+h+1
    safe(h,D,'selector:29-35,195')
    stage='loader-check';safe(h,D,'loader:334-340,373-377',twice=True)
    stage='CL6-postcheck';safe(h,D,'chain6_v8:141-145,251,554',n=2,twice=True)
    safe(h,D,'supplemental/q162/m2_first.py:197-198; chain6_v8:251,541 or 554',n=2,twice=True)
    # Each successful A49 invocation can be followed by both certify2 and handle acceptance.
    # M.ok_closed imported from pinned previous frozen file, confirmed against FPIN L88.


def wrapper():
    global branch,stage
    branch='CL7-W6-outer';stage='W6-normalize';h=B+3
    put('g2cl7:36-43 or cl7bind:73-88','gcd normalization',5,h,'G')
    ints('g2cl7:36-43 or cl7bind:73-88',150,10,h,'six original values; at most five distinct; padding through 5; repeat // for cl7bind L87')
    put('cl7bind:63-65','domain gcd',5,h,'G');ints('cl7bind:63-65',15,0,h)
    stage='W6-close';D=2*h+8
    safe(h,D,'g2cl7:45 or cl7bind:90',twice=True)
    ints('g2cl7:46 or cl7bind:91',0,1,D+h)
    slots('g2cl7:46-47 or cl7bind:91-92',1+6*8,32*(D+h+1),'Fraction recovery + nrm original 6 speeds, includes floor and comparison')


def tsv(name,header,rows):
    with (ROOT/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header);w.writerows(rows)

def summary(meta):
    for br in BRANCHES:run_branch(br,meta)
    wrapper()
    tsv('a49_cost.tsv',['exit','stage','frozen_location','unit','max_count','operand_bits_bound','raw_temp_bits_bound','primitive','unit_cost','cost_polynomial','constant','growing','status','note'],ROWS)
    tsv('call_counts.tsv',['exit','stage','frozen_location','callee_or_loop','rank_or_width','max_count','note'],CALLS)
    # Aggregate candidate polynomials, exact nonnegative integer coefficients.
    tsv('p6_candidates.tsv',['exit','degree','c0','c1','c2','c3','c4','scope'],[(br,len(p.c)-1,*[p[i] for i in range(5)],('outer only; add core+loader' if br=='CL7-W6-outer' else 'per A49 call arithmetic; includes CL6 loader and postchecks except plane-prefix; excludes runtime/counters and pre-A49 endpoint work')) for br,p in TOTAL.items()])
    tsv('grid_counts.tsv',['site','k','denominators','points','column_visits','prep_mods','max_improvements'],[(site,k,','.join(map(str,ds)),sum(d**k for d in ds),5*sum(d**k for d in ds),5*k*len(ds),sum(d//2 for d in ds)) for site,k,ds in [('L135',3,DS),('L144',2,DS),('L146',2,tuple(range(13,25)))]] )
    tsv('fraction_expansion.tsv',['exit','stage','location','slots','raw_integer_operand_bits','gcd_max','mul_div_max','add_compare_max','model'],[(r[0],r[1],r[2],r[4],r[6],f'8*({r[4]})',f'24*({r[4]})',f'8*({r[4]})','4*Phi(2*h+4); G from Q160; alternative expansion, not additive') for r in ROWS if r[7]=='F'])
    tsv('stage_polynomials.tsv',['exit','stage','c0','c1','c2','c3','c4'],[(br,st,*[p[i] for i in range(5)]) for (br,st),p in STAGES.items()])
    worst=P(0)
    for br in BRANCHES[:7]:worst=worst.max(TOTAL[br])
    tsv('p6_envelope.tsv',['scope','c0','c1','c2','c3','c4'],[('one CL6 A49 nonplane invocation, coefficientwise max; candidate only',*[worst[i] for i in range(5)])])
    tsv('polynomial_eval.tsv',['exit','b','exact_cost','decimal_digits'],[(br,b,p(b),len(str(p(b)))) for br,p in TOTAL.items() for b in (8,32,64,128,1024)])
    (ROOT/'finite_meta.json').write_text(json.dumps(meta,sort_keys=True,indent=2)+'\n')
    # static counts per exit, excluding dynamic GSO/Euclid and arithmetic rows
    sums=defaultdict(Counter)
    for br,st,loc,fn,r,n,note in CALLS:
        if n.isdigit():sums[br][fn]+=int(n)
    keys=['hkz','lll','shortest_coeff','SVP visit nodes','kernel','affine_integer','bezout','egcd','image_basis','centre_grid','grid candidates','grid column visits','dual','time_at','nearest','lift_projection','closed_integer_check','plane_time HANDOFF']
    tsv('exit_counts.tsv',['exit',*keys],[(br,*[sums[br][k] for k in keys]) for br in list(BRANCHES)+['CL7-W6-outer']])


def replay():
    sys.path.insert(0,str(IN/'a49'))
    import selector as sel
    import lattice as lat
    sel.finite_table() # preload once; only frozen core, not whole loader
    expected={}; sources=defaultdict(set)
    # Representative complete logs: deduplicate exact inputs, reject mismatches.
    for p in sorted(IN.glob('logs/**/run/*.a49.tsv'))+sorted(IN.glob('logs/**/run/out/*.a49.tsv')):
        for line in p.read_text().splitlines():
            a=line.split('\t')
            if len(a)!=4:continue
            try:u=tuple(map(int,a[0].split(','))); t=F(int(a[1]),int(a[2]))
            except ValueError:continue
            if len(u)!=5:continue
            val=(a[3],t);assert u not in expected or expected[u]==val,(p,u)
            expected[u]=val;sources[u].add(str(p.relative_to(IN)))
    # W6 logs: use a bounded deterministic sample across all distinct branches, plus full CL6 logs.
    for p in sorted(IN.glob('logs/q111/*.calls.tsv')):
        seen=Counter()
        for line in p.read_text().splitlines():
            a=line.split('\t')
            if len(a)!=4 or a[2] not in BRANCHES:continue
            try:u=tuple(map(int,a[1].split(',')));t=F(a[3])
            except ValueError:continue
            if len(u)!=5 or seen[a[2]]>=12:continue
            seen[a[2]]+=1;val=(a[2],t);assert u not in expected or expected[u]==val,(p,u)
            expected[u]=val;sources[u].add(str(p.relative_to(IN)))
    # all 6 chain witness inputs
    p=IN/'logs/q161/l146/witreplay161.out'
    for line in p.read_text().splitlines():
        if not line.startswith('{'):continue
        d=json.loads(line);u=tuple(d['u']); a=d['a49'][0];val=(a[3],F(int(a[1]),int(a[2])))
        assert u not in expected or expected[u]==val
        expected[u]=val;sources[u].add(str(p.relative_to(IN)))
    # 12 signed/scaled + L146 independent checks from first 12 actual selector witnesses
    p=IN/'logs/q161/l146/witv161.out'
    for line in p.read_text().splitlines()[:12]:
        d=json.loads(line);u=tuple(d['speeds']);expected[u]=(d['branch'],F(d['t']));sources[u].add(str(p.relative_to(IN)))
    # Add deterministic directed inputs to obtain missing rank4/Z14/middle if logs do not have them.
    rng=random.Random(166); wanted=set(BRANCHES[:7])-set(x[0] for x in expected.values())
    for _ in range(400):
        if not wanted:break
        u=tuple(sorted(rng.sample(range(100,1500),5)));s=sel.select(u)
        if s.branch in wanted:expected[u]=(s.branch,s.time);sources[u].add('directed self baseline');wanted.remove(s.branch)
    counts=[]; mismatches=[]; agg=defaultdict(Counter)
    for u,(br,t) in sorted(expected.items()):
        c=Counter(); stack=[]; ranks=defaultdict(Counter)
        def tracer(frame,event,arg):
            filename=frame.f_code.co_filename
            if filename not in (sel.__file__,lat.__file__):return None
            fn=frame.f_code.co_name; line=frame.f_lineno
            if event=='call':
                if fn in ('lll','hkz','shortest_coeff','gso'):
                    r=len(frame.f_locals['rows']);c[f'{fn}[{r}]']+=1
                else:c[fn]+=1
                if fn=='visit':
                    # find nearest shortest_coeff ancestor
                    f=frame.f_back
                    while f and f.f_code.co_name!='shortest_coeff':f=f.f_back
                    if f:c[f'visit[{len(f.f_locals["rows"])}]']+=1
            elif event=='line':
                if filename==sel.__file__:
                    if line in (135,144,146):c[f'line{line}']+=1
                    if fn=='centre_grid' and line in (93,95,100):
                        c[f'grid{line}']+=1
                        site=frame.f_back.f_lineno
                        c[f'grid{line}@{site}']+=1
                elif filename==lat.__file__:
                    if line in (25,111,125,128,133):c[f'lat{line}']+=1
            return tracer
        sys.settrace(tracer)
        try:s=sel.select(u)
        finally:sys.settrace(None)
        n,d=s.time.numerator,s.time.denominator
        closed=0<n<d and all(6*min((v*n)%d,d-(v*n)%d)>=d for v in u)
        match=(s.branch,s.time)==(br,t)
        if not closed or not match:mismatches.append((u,br,t,s.branch,s.time,closed))
        for r,lim in SVP.items():
            assert c[f'visit[{r}]'] <= (lim+1)*c[f'shortest_coeff[{r}]'],(u,r,c)
        assert c['grid93']<=6083*c['line135']+649*c['line144']+4250*c['line146'],(u,c)
        for site,cap in ((135,6083),(144,649),(146,4250)):
            assert c[f'grid93@{site}']<=cap*c[f'line{site}'],(u,site,c)
            assert c[f'grid95@{site}']<=5*cap*c[f'line{site}'],(u,site,c)
        if s.branch in BRANCHES[:7]:
            stat=Counter()
            for b0,st,loc,fn,r,n0,note in CALLS:
                if b0==s.branch and n0.isdigit():stat[fn]+=int(n0)
            for fn in ('hkz','lll','shortest_coeff'):
                assert sum(c[f'{fn}[{r}]'] for r in range(1,5))<=stat[fn],(u,fn,c,stat)
            for fn in ('kernel','affine_integer','bezout','egcd','image_basis','centre_grid','dual','time_at','nearest','lift_projection'):
                assert c[fn]<=stat[fn],(u,fn,c,stat)
        for k,v in c.items():agg[s.branch][k]=max(agg[s.branch][k],v)
        counts.append((','.join(map(str,u)),br,str(t),s.branch,str(s.time),int(closed),int(match),';'.join(sorted(sources[u])),json.dumps(c,sort_keys=True,separators=(',',':'))))
    tsv('replay.tsv',['input','expected_branch','expected_time','actual_branch','actual_time','closed','match','source','trace_counts'],counts)
    tsv('replay_max.tsv',['branch','counter','observed_max'],[(br,k,v) for br,c in sorted(agg.items()) for k,v in sorted(c.items())])
    by=Counter(row[3] for row in counts)
    text=f'command: python3 -I -S -B recalc.py\nPython: {sys.version.split()[0]}\nunique direct inputs: {len(counts)}\nbranches: {dict(sorted(by.items()))}\nL146 executions: {sum(json.loads(x[-1]).get("line146",0) for x in counts)}\nclosed+match failures: {len(mismatches)}\nmissing directed branches: {sorted(wanted)}\nFull loader/chain not run: dependencies absent. Direct frozen selector only.\n'
    (ROOT/'replay.log').write_text(text)
    assert not mismatches,mismatches[:1]

def extra_tables(meta):
    # Separate one-time fixed-table ingestion from per invocation mask work.
    d=json.loads((IN/'a49/finite.json').read_bytes()); L=meta['bytes']; K=meta['mask_bits']; nd=meta['hex_digits']
    raw_a49=sum((IN/'a49'/x).stat().st_size for x in ('selector.py','lattice.py','poly45.py','finite.json','Q109-NOTE.txt'))
    zbytes=next((IN/'a49/zip').glob('*.zip')).stat().st_size
    tsv('load_cost.tsv',['location','phase','object','count','width','cost_or_parameter','status'],[
      ('selector:39-41; loader:363','once','UTF8 read + JSON tokenization',L,'8-bit bytes',f'{L}*C_parse_byte + C_alloc_fixed','parameter: actual parser/allocation not pinned'),
      ('selector:41','once','hex digits, naive shift+OR',nd,K+1,str(2*nd*(K+2)),'candidate abstract bit model, no CPython claim'),
      ('selector:41','once','mask keys int parsing',146,8,'146*3*(9*9+9)','candidate decimal digit Horner (<=3 digits)'),
      ('selector:39-41','once','time pairs, two <=3 digit integers each',2*meta['times'],10,str(2*meta['times']*3*(11*11+11)),'candidate decimal digit Horner'),
      ('selector:41','once','mask table payload upper bound',146,K,str(146*K)+' bits (excludes object overhead)','TEST fixed readout'),
      ('loader:94-110,113-331,363','once','A49 SHA, zip-member verify, AST and capability gate',f'raw members {raw_a49} bytes, zip {zbytes} bytes','fixed source','C_A49_load_pins(raw_bytes,zip_bytes,AST); other packages excluded','parameter; actual crypto/ZIP/AST implementation not in supplied source'),
      ('selector:46-48','per finite','5 mask reads + 1 time record',6,K,'C_lookup_fixed(146,9789)','parameter for actual dict/list/cache, comparison envelope already charged'),
      ('selector:48,51','per finite','4 AND + 1 neg + 1 AND + bit_length',7,K,str(7*(K+1)),'candidate fixed linear bit operations')])
    # Q162 vs Q160: identical m/B/R and common exact recurrence or common rational envelope.
    def logup(a):return F((a**64-1).bit_length(),64)
    assert 3**5<2**8 and 6**5<2**13
    old={}
    with (ROOT/'supplemental/q162/kernel_summary.tsv').open() as f:
        for row in csv.DictReader(f,delimiter='\t'):
            if int(row['k'])==int(row['R']):old[int(row['m']),int(row['R'])]=int(row['U'])
    rows=[]
    for m,lh in ((5,46),(6,58)):
        for alpha,kind in ((m*31,'Q162 box'),(lh,'Q160 LH candidate')):
            mu=1; ell=F(0)
            for r in range(1,m):
                a=alpha*mu;mu=2*a*3**a.bit_length()*mu
                ell=F(18,5)*ell+F(13,5)*(1+logup(alpha))
                rational=ell.numerator//ell.denominator+1
                if kind=='Q162 box':assert rational==old[m,r],(m,r,rational,old[m,r])
                rows.append((m,5,r,alpha,kind,mu.bit_length(),rational,old[m,r], 'candidate B=5; LH not signed' if alpha==lh else 'candidate B=5; Q162 preserved'))
    tsv('q162_q160_compare.tsv',['m','B','R','alpha','alpha_origin','common_exact_recurrence_U_bits','common_rational_U_bits','original_q162_U_bits','status'],rows)

if __name__=='__main__':
    n=verify();meta=finite_meta();summary(meta);extra_tables(meta);replay();assert verify()==n
    print(f'{n} input hashes + zip members verified; {len(ROWS)} cost rows, {len(CALLS)} call rows')
    print((ROOT/'replay.log').read_text(),end='')
