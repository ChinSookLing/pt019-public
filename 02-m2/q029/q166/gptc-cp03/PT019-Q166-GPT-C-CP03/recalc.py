"""Q166 CP03: independent exact local bounds. Standard library, no network.
python3 -I -S -B recalc.py [--no-replay]
All generated bounds are TEST / candidate; see report for assumptions.
"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd, isqrt, factorial
from collections import Counter
import csv, hashlib, sys, zipfile
ROOT=Path(__file__).resolve().parent
IN=ROOT/'inputs'
sys.dont_write_bytecode=True
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)

class P:
    def __init__(self,*c): self.c=tuple(c)
    @staticmethod
    def of(x): return x if isinstance(x,P) else P(x)
    def __getitem__(self,i):return self.c[i] if i<len(self.c) else 0
    def __add__(self,o):
        o=P.of(o);return P(*(self[i]+o[i] for i in range(max(len(self.c),len(o.c)))))
    __radd__=__add__
    def __mul__(self,o):
        o=P.of(o);c=[0]*(len(self.c)+len(o.c)-1)
        for i,a in enumerate(self.c):
            for j,b in enumerate(o.c):c[i+j]+=a*b
        return P(*c)
    __rmul__=__mul__
    def __pow__(self,n):
        q=P(1)
        for _ in range(n):q=q*self
        return q
    def __call__(self,b):return sum(v*b**i for i,v in enumerate(self.c))
    def __str__(self):return '+'.join(str(x)+(f'*b^{i}' if i>1 else '*b' if i else '') for i,x in enumerate(self.c) if x) or '0'
    def coeffs(self):return ','.join(map(str,self.c))

def mx(*args):
    a=[P.of(x) for x in args];return P(*(max(x[i] for x in a) for i in range(max(len(x.c) for x in a))))
B=P(0,1)
def cl2(n):return (n-1).bit_length()  # exact ceil(log2 n), n>=1

def A(h):return h+1
def M(h):return (h+1)**2
def G(h):return (2*h+3)*M(h) # signed-safe Euclidean model, candidate normalization

def tsv(name,headers,rows):
    with (ROOT/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(headers);w.writerows(rows)

def verify():
    counts=[]
    for file in ('INPUT_SHA256SUMS','REFERENCE_SHA256SUMS'):
        n=0
        for line in (ROOT/file).read_text().splitlines():
            digest,name=line.split(maxsplit=1);name=name.lstrip('*')
            assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name;n+=1
        counts.append(n)
    with zipfile.ZipFile(next((IN/'a49/zip').glob('*.zip'))) as z:
        for name in ('selector.py','lattice.py','poly45.py','finite.json','Q109-NOTE.txt'):
            names=[x for x in z.namelist() if x.rsplit('/',1)[-1]==name]
            assert len(names)==1 and z.read(names[0])==(IN/'a49'/name).read_bytes(),name
    return counts

class Engine:
    def __init__(self,record=True):self.record=record;self.rows=[];self.meta=[];self.totals={};self.path=''
    def note(self,site,unit,r,count,inp,out,lift,details):
        if self.record:self.meta.append((self.path,site,unit,r,str(count),str(inp),str(out),str(lift),details,'TEST/candidate'))
    def put(self,site,unit,n,H,kind,desc=''):
        if not self.record:return
        n=P.of(n);H=P.of(H)
        # H is an inclusive operand-width envelope for the source slot/block.
        # Slot model F expands a fixed finite rational operation (including floor,
        # round, mod 1 and F(F,F)) into 4 gcd, 12 mul/div, 12 add/compare at R.
        if kind=='F':R=2*H+3;na,nm,ng=12*n,12*n,4*n
        elif kind=='A':R=H+1;na,nm,ng=n,P(0),P(0)
        elif kind=='M':R=2*H+1;na,nm,ng=P(0),n,P(0)
        elif kind=='G':R=H+1;na,nm,ng=P(0),P(0),n
        elif kind=='S': # integer sqrt binary search (abstract algorithm)
            R=2*H+3;na,nm,ng=n*(H+2)*8,n*(H+2)*2,P(0)
        else:raise ValueError(kind)
        # For F charge all at widened R; integer primitive groups use H.
        s=R if kind in ('F','S') else H
        cost=na*A(s)+nm*M(s)+ng*G(s)
        self.totals[self.path]=self.totals.get(self.path,P(0))+cost
        self.rows.append((self.path,site,unit,kind,str(n),str(H),str(R),str(na),str(nm),str(ng),str(s),str(cost),str(cost[0]),str(P(0,*cost.c[1:])), 'TEST/candidate arithmetic; runtime excluded',desc))
    def ints(self,site,na,nm,h,desc=''):
        self.put(site,'integer add/sub/compare',na,h,'A',desc);self.put(site,'integer mul/div/mod',nm,h,'M',desc)
    def frac(self,site,n,h,desc=''):self.put(site,'rational source scalar slots',n,h,'F',desc)

# Rational propagation. For reduced a/b and c/d, product/quotient height <=h+k,
# sum/sub height <=h+k+1. Use an extra one for zero, sign, or conversion.
def dotH(x,y,n):return n*(x+y+1)+1

def subH(x,y,c):return x+y+c+2

def gso(E,h,r,a,site,n=1):
    h=P.of(h);bs=[];ss=[];maxh=h;slots=0
    for i in range(r):
        v=h
        for j in range(i):
            d=dotH(h,bs[j],a);mu=d+ss[j]+1
            v=subH(v,bs[j],mu)
            maxh=mx(maxh,d,mu,v);slots+=4*a+1
        d=dotH(v,v,a);bs.append(v);ss.append(d);maxh=mx(maxh,v,d);slots+=2*a
    E.frac(site,n*slots,maxh,f'gso rank={r}, ambient={a}; dot+ratio+sub per predecessor and final squared norm')
    return bs,ss,maxh

def project(E,h,orth,ambient,site,n=1):
    H=P.of(h);maxh=H
    for b in orth:
        d=dotH(H,b,ambient);s=dotH(b,b,ambient);q=d+s+1
        H=subH(H,b,q);maxh=mx(maxh,b,d,s,q,H)
    E.frac(site,n*len(orth)*(6*ambient+1),maxh,'two dot products, F ratio, sub per orthogonal vector')
    return H

def euclidT(h):return 2*h+3

def euclidE(h):return 8*h+20  # coefficients and q*coefficient, signed raw envelope

def egcd(E,h,n,site):
    T=euclidT(h);H=euclidE(h)
    E.ints(site,n*(4*T+4),n*(4*T+3),H,'divmod charged twice, 2 products+2 subtractions, checks and final signs')
    E.note(site,'egcd loops/call',0,T,h,H,0,f'calls <= {n}; signed Euclid; coefficient bound by quotient product')
    return H,T

def bez(E,h,k,site):
    H,T=egcd(E,h,k,site+' -> lattice:22-29');out=k*H+1
    E.ints('lattice:32-38 '+site,2*k,k*(k-1)//2,out,'bezout coefficient prefix multiplication')
    return out,k*T

def affine(E,h,n,r,site,rhs=None,homogeneous=False):
    # Rows are independent in the bound domain. Use k=n on every row if
    # dependence is not ruled out (this script uses independent selector sites).
    h=P.of(h);rhs=P.of(h if rhs is None else rhs);base=P(1);point=P(1);egloops=P(0)
    for j in range(r):
        k=n-j
        weights=h+base+cl2(n)+2
        want=mx(rhs,h+point+cl2(n)+2)+1
        co,t=bez(E,weights,k,site+f' row{j+1} lattice:48');egloops+=t
        ee,t=egcd(E,weights,k-1,site+f' row{j+1} lattice:64');egloops+=(k-1)*t
        step=co+base+cl2(k)+2
        q=want+1
        nextpoint=mx(point,step+q)+2
        nextbase=base+(k-1)*(ee+2)
        H=mx(weights,want,co,step,q,nextpoint,nextbase,ee)
        # k*n for weights, n for dot(point), k*n for step, n for point update,
        # and (k-1) pairs: 2 x (2-term combo) x n plus divisions and signs.
        nm=2*k*n+2*n+2+(k-1)*(4*n+3)
        na=2*k*n+2*n+10+4*k+(k-1)*(4*n+4)
        E.ints(site+f' row{j+1} lattice:43-68',na,nm,H,'weights, want, particular point, paired integer combinations; EGCD separately charged')
        base=nextbase;point=P(1) if homogeneous else nextpoint
        E.note(site,f'affine row {j+1}',k,1,h,base,point,'independent rows; zero RHS point remains 0')
    return base,point,egloops

def lll(E,h,l,r,a,site):
    h,l=P.of(h),P.of(l)
    if r<2:
        E.note(site,'LLL early return',r,0,h,h,l,'no GSO or iteration');return h,l,P(0),P(0),P(0),P(0)
    D=r*a*h+1  # positive common denominator product, no materialized scaling
    H=D+h+1 # each scaled input entry
    X=2*H+cl2(a)+1  # norm squared initial <=2^X
    pot=r*(r+1)//2*X # includes invariant full determinant
    S=3*pot;I=2*S+(r-1)
    J=pot+cl2(r)+3 # norm envelope at start of each outer iteration and final
    V=J+(r-1)*(pot+J+3) # within descending size reduction of one row
    C=V+pot+3 # rounded integer quotient
    T=V+(r-1)*H+factorial(r).bit_length()+2 # Cramer coefficient of total transform
    T0=J+(r-1)*H+factorial(r).bit_length()+2
    L=T+l+cl2(r)+2;L0=T0+l+cl2(r)+2
    row=mx(V,D);out=mx(J,D)
    _,_,g=gso(E,row,r,a,site+' -> lattice:122,129,135',1+r*I)
    E.frac(site+' lattice:125-130',(r-1)*I*(2*a+1)+5*I,mx(g,row+C+row+2),'round+row sub; Lovasz square, subtraction, multiply, compare (5 slots incl constant)')
    E.ints(site+' lattice:128,133-136',((r-1)*a+8)*I,(r-1)*a*I,mx(L,L+C+2),'lift update and iteration comparisons; lifts integral, transform bound via minors')
    E.note(site,'LLL swaps',r,S,h,out,L0,f'D={D}; H={H}; potential exponent={pot}; within-row={V}')
    E.note(site,'LLL iterations',r,I,h,row,L,f'coefficient width={C}; transform width={T}; GSO <= {1+r*I}')
    E.note(site,'LLL size reductions',r,(r-1)*I,h,row,L,'descending j; nonzero subset')
    return out,L0,S,I,(r-1)*I,1+r*I

def svp_constants(r):
    # Lovasz + size reduction -> s_i >= s_0/2^i. Count integer interval.
    widths=[isqrt(4*(1<<i))+1 for i in range(r)]
    level=1;nodes=1;levels=[1]
    for w in reversed(widths):level*=w;nodes+=level;levels.append(level)
    coeff=[0]*r
    for i in range(r-1,-1,-1):
        u=1<<i;ceil_sqrt=isqrt(u)+(isqrt(u)**2<u)
        coeff[i]=(sum(coeff[i+1:])+1)//2+ceil_sqrt
    return widths,levels,nodes,coeff

def svp(E,h,r,a,site):
    h=P.of(h);widths,levels,N,co=svp_constants(r);C=P(max(co).bit_length())
    _,_,G0=gso(E,h,r,a,site+' -> lattice:142')
    # bound is always a squared norm of a fixed-coefficient candidate (or row0).
    norm=dotH(dotH(h,C,r),dotH(h,C,r),a)
    center=dotH(G0,C,r)+2
    delta=C+center+1
    term=2*delta+G0+2
    spent=r*(term+1)+1
    radius=mx(norm,spent)+mx(norm,spent)+G0+3
    sqrtarg=radius+2*center+4
    spread=sqrtarg+1;endpoints=center+spread+3
    H=mx(norm,G0,center,term,spent,radius,sqrtarg,endpoints)
    # Each node has <=r dot terms for center, plus tests, divide, floor,
    # denominator square, radius product, endpoint arithmetic, and incoming term.
    E.frac(site+' lattice:147-163',N*(2*r+24),H,'includes incoming edge spent update, center, radius, square, floor and comparison')
    E.put(site+' lattice:158','integer isqrt',N,sqrtarg,'S','binary-search abstract algorithm, not actual CPython instructions')
    E.ints(site+' lattice:158-163',16*N,6*N,endpoints,'floor/ceil endpoints and iteration control; overcount all nodes')
    E.note(site,'SVP visit incl root',r,N,h,C,0,f'level widths i=0..r-1: {widths}; level nodes={levels}; |c_i|<={co}')
    return C,N

def comboR(E,x,h,k,a,site,n=1):
    out=dotH(x,h,k);E.frac(site,n*2*k*a,mx(x,h,out),'rational combo via dot for each coordinate');return out

def comboI(E,x,h,k,a,site,n=1):
    out=x+h+cl2(k)+2;E.ints(site,n*k*a,n*k*a,out,'integer combo; product and signed sum');return out

def hkz(E,h,l,r,a,site):
    h,l=P.of(h),P.of(l)
    H,L,_,_,_,_=lll(E,h,l,r,a,site+' -> lattice:170')
    if r<2:
        E.note(site,'HKZ output',r,1,h,H,L,'rank1 immediate return');return H,L
    C,N=svp(E,H,r,a,site+' -> lattice:173')
    W,_=bez(E,C,r,site+' -> lattice:174')
    K,_,_=affine(E,W,r,1,site+' -> lattice:176',rhs=1,homogeneous=True)
    X=mx(C,K)
    Z=comboR(E,X,H,r,a,site+' lattice:177',r)
    Y=comboI(E,X,L,r,a,site+' lattice:178',r)
    J=project(E,Z,[Z],a,site+' lattice:179',r-1)
    R,RC=hkz(E,J,P(1),r-1,a,site+f'/r{r-1}')
    O=comboR(E,RC,Z,r-1,a,site+' lattice:183',r-1)
    LI=comboI(E,RC,Y,r-1,a,site+' lattice:184',r-1)
    q=dotH(O,Z,a)+dotH(Z,Z,a)+2
    Out=subH(O,Z,q);OL=LI+Y+q+2
    E.frac(site+' lattice:185-186',(r-1)*(6*a+2),mx(O,Z,q,Out),'two dots, rational quotient, round, sub')
    E.ints(site+' lattice:187',(r-1)*a,(r-1)*a,mx(LI,Y,q,OL),'integral lift realignment')
    Out=mx(Z,Out);OL=mx(Y,OL)
    E.note(site,'HKZ output',r,1,h,Out,OL,f'LLL out={H}; shortest coeff={C}; bezout={W}; completion={X}; projected input={J}; recursive lift={RC}')
    return Out,OL

def image(E,h,z,r,k,a,site):
    h,z=P.of(h),P.of(z)
    O,_,_=gso(E,z,k,a,site+' lattice:97')
    J=project(E,h,O,a,site+' lattice:98',r)
    fac=r*a*J+1;pts=J+fac+2;lift=h
    E.put(site+' lattice:99','lcm gcd',r*a,fac,'G','product of denominators bounds positive lcm')
    E.ints(site+' lattice:99',r*a,2*r*a,fac,'lcm integer multiply/divide; denominator reads not arithmetic')
    E.frac(site+' lattice:100',2*r*a,pts,'scale and exact integer conversion')
    loops=P(0)
    for p in range(sum(r-j-1 for j in range(r-k))):
        T=euclidT(pts);C=pts+2*T+3;loops+=T
        pts=pts+C+1;lift=lift+C+1
        E.ints(site+f' lattice:110-113 pair{p+1}',(2*a+4)*T,(2*a+1)*T,mx(pts,lift),'paired floor-Euclid; quotient product telescopes; projected integer rows and integer lifts')
    out=mx(pts,fac)
    E.frac(site+' lattice:115',(r-k)*a,out,'restore Fraction entries from fixed factor')
    E.ints(site+' lattice:102-115',4*r*a,0,mx(pts,lift),'pivot tests and fixed loop control')
    E.note(site,'image_basis loops',r,loops,h,out,lift,f'{k} independent normals in row span; factor width={fac}')
    return out,lift,loops

# Main table: independent generic local bounds and one fully connected rank4 prefix.
def generate():
    E=Engine();summ=[];const=[]
    for r in (2,3,4):
        widths,levels,nodes,c=svp_constants(r)
        const.append((r,','.join(map(str,widths)),','.join(map(str,levels)),nodes,','.join(map(str,c)),max(c).bit_length(),{2:12,3:65,4:396}[r]))
        assert nodes=={2:13,3:66,4:397}[r]
    for r in (1,2,3,4):
        E.path=f'local_HKZ_r{r}';h,l=hkz(E,B,B,r,5,'lattice:169-188')
        summ.append((E.path,str(h),str(l),'b bounds both local rational components and integer lifts'))
    for r in (2,3,4):
        E.path=f'local_LLL_r{r}';h,l,*_=lll(E,B,B,r,5,'lattice:118-137')
        summ.append((E.path,str(h),str(l),'b bounds local inputs; integral lifts'))
    for k in (1,2,3):
        E.path=f'local_image_4x5_k{k}';h,l,_=image(E,B,B,4,k,5,'lattice:95-115')
        summ.append((E.path,str(h),str(l),'b bounds integer relations and independent normals'))
    for k in (1,2,3):
        E.path=f'local_affine_5_k{k}';h,l,_=affine(E,B,5,k,'lattice:41-69',rhs=B)
        summ.append((E.path,str(h),str(l),'first output basis width; second particular point width; independent rows'))
    E.path='rank4_geometry_prefix';H,_,_=affine(E,B,5,1,'selector:154',homogeneous=True);bez(E,B,5,'selector:155')
    h,l=hkz(E,H,H,4,5,'selector:156');E.ints('selector:158-159',6,5,2*h+4,'shortest relation norm squared and exit test')
    summ.append((E.path,str(h),str(l),'b normalized U; stops before dual/time_at at selector:160'))
    tsv('svp_constants.tsv',['rank','children_by_i_ascending','nodes_by_depth_incl_root','node_total','abs_coeff_bounds_i_ascending','coeff_bits','Q070_registered_nonroot_cap'],const)
    tsv('a49_cost.tsv',['path','frozen_location','unit','kind','max_count','operand_bits_bound','raw_temp_bits_bound','integer_A_count','integer_M_count','gcd_count','priced_integer_bits','cost_polynomial','constant','growing','status','detail'],E.rows)
    tsv('heavy_bounds.tsv',['path','site','unit','rank_or_active_cols','max_count','input_bits','output_or_current_bits','lift_or_point_bits','details','status'],E.meta)
    tsv('height_summary.tsv',['path','output_row_or_basis_bits','output_lift_or_point_bits','domain'],summ)
    tsv('heavy_polynomials.tsv',['path','polynomial','coefficients_ascending','eval_b8','eval_b16','eval_b32','eval_b64','status'],[(p,str(v),v.coeffs(),v(8),v(16),v(32),v(64),'TEST/candidate; arithmetic only') for p,v in E.totals.items()])
    return E

def width(x):
    if isinstance(x,F):return max(1,abs(x.numerator).bit_length(),x.denominator.bit_length())
    if isinstance(x,int):return max(1,abs(x).bit_length())
    if isinstance(x,(tuple,list)):return max([1]+[width(v) for v in x])
    raise TypeError(type(x))

def replay():
    sys.path.insert(0,str(IN/'a49'))
    import selector as sel
    import lattice as lat
    data={}
    with (ROOT/'reference_cp02/cp01_replay.tsv').open() as f:
        for x in csv.DictReader(f,delimiter='\t'):
            u=tuple(map(int,x['input'].split(',')));br=x['actual_branch']
            if br!='finite':data.setdefault(br,[]).append((u,F(x['actual_time'])))
    cases={}
    for br,vals in sorted(data.items()):
        vals.sort(key=lambda x:(width(x[0]),x[0]));
        for u,t in (vals[0],vals[-1]):cases[u]=(br,t,'CP01 frozen-reference trace')
    for u,br,t in [((111,166,238,277,336),'rank2',F(218909,858438)),((69,102,104,183,254),'rank3',F(39148,61993))]:cases[u]=(br,t,'Q161 baseline')
    for bits in (32,64,128):
        u=tuple((1<<(bits-1))+(int.from_bytes(hashlib.sha256(f'CP03/{bits}/{i}'.encode()).digest(),'big')% (1<<(bits-1))) for i in range(5))
        cases[u]=(None,None,'new deterministic stress; no expected branch/time')
    rows=[];local=[];agg=Counter(); E=Engine(False)
    tracked={'lll','hkz','shortest_coeff','affine_integer','image_basis','egcd','gso'}
    for case,(u,(expected,t,origin)) in enumerate(sorted(cases.items()),1):
        active={};cnt=Counter();checked=Counter();locrows=[];seq=0
        def tracer(frame,event,arg):
            nonlocal seq
            if frame.f_code.co_filename!=lat.__file__:return None
            fn=frame.f_code.co_name;fl=frame.f_locals
            if event=='call':
                if fn=='visit':
                    p=frame.f_back
                    while p and p.f_code.co_name!='shortest_coeff':p=p.f_back
                    if p in active:active[p]['loops']+=1
                    return None
                if fn not in tracked:return None
                seq+=1;cnt[fn]+=1;d={'seq':seq,'loops':0,'swaps':0,'reductions':0,'gsos':0,'maxrow':0,'maxlift':0}
                if fn in ('lll','hkz','shortest_coeff','gso','image_basis'):
                    d.update(h=width(fl['rows']),r=len(fl['rows']),a=len(fl['rows'][0]) if fl['rows'] else 0)
                if fn in ('lll','hkz'):d['l']=width(fl['lifts'])
                if fn=='affine_integer':d.update(h=width(fl['rows']),rhs=width(fl['rhs']),r=len(fl['rows']),n=fl['n'],zero=not any(fl['rhs']))
                if fn=='image_basis':d.update(z=width(fl['normals']),k=len(fl['normals']))
                if fn=='egcd':d.update(h=width((fl['a'],fl['b'])),r=0)
                if fn=='gso' and frame.f_back in active and frame.f_back.f_code.co_name=='lll':active[frame.f_back]['gsos']+=1
                active[frame]=d;return tracer
            if frame not in active:return None
            d=active[frame];line=frame.f_lineno
            if event=='line':
                if fn=='lll':
                    if line==130:d['loops']+=1
                    if line==128:d['reductions']+=1
                    if line==133:d['swaps']+=1
                    if line in (122,125,128,129,130,135,137):
                        d['maxrow']=max(d['maxrow'],width(fl['rows']));d['maxlift']=max(d['maxlift'],width(fl['lifts']))
                elif fn=='egcd' and line==25:d['loops']+=1
                elif fn=='image_basis' and line==111:d['loops']+=1
                return tracer
            if event!='return':return tracer
            del active[frame];h=P(d['h']);r=d['r'];a=d.get('a',0);l=P(d.get('l',1));checks=[];ob=0;lim=0;ol=0;llim=0;extra=''
            if fn=='lll':
                H,L,S,I,Red,Gso=lll(E,h,l,r,a,'replay');ob=width(arg[0]);ol=width(arg[1]);lim=H(0);llim=L(0)
                checks=[d['loops']<=I(0),d['swaps']<=S(0),d['reductions']<=Red(0),d['gsos']<=Gso(0),ob<=lim,ol<=llim]
                if r>=2:
                    D=r*a*d['h']+1;H0=D+d['h']+1;pot=r*(r+1)//2*(2*H0+cl2(a)+1);J=pot+cl2(r)+3;V=J+(r-1)*(pot+J+3)
                    Lmax=V+(r-1)*H0+factorial(r).bit_length()+2+d['l']+cl2(r)+2
                    checks.extend((d['maxrow']<=max(V,D),d['maxlift']<=Lmax))
                extra=f'iterations={d["loops"]}/{I(0)}; swaps={d["swaps"]}/{S(0)}; reductions={d["reductions"]}/{Red(0)}; GSO={d["gsos"]}/{Gso(0)}; observed max row/lift={d["maxrow"]}/{d["maxlift"]}'
            elif fn=='hkz':
                H,L=hkz(E,h,l,r,a,'replay');ob,ol=width(arg[0]),width(arg[1]);lim,llim=H(0),L(0);checks=[ob<=lim,ol<=llim]
            elif fn=='shortest_coeff':
                _,_,N,C=svp_constants(r);ob,lim=width(arg),max(C).bit_length();checks=[d['loops']<=N,all(abs(x)<=c for x,c in zip(arg,C))];extra=f'nodes={d["loops"]}/{N}; coeff={arg}'
            elif fn=='affine_integer':
                H,L,_=affine(E,h,d['n'],r,'replay',rhs=P(d['rhs']),homogeneous=d['zero']);ob,ol=width(arg[1]),width(arg[0]);lim,llim=H(0),L(0);checks=[ob<=lim,ol<=llim]
            elif fn=='image_basis':
                H,L,T=image(E,h,P(d['z']),r,d['k'],a,'replay');ob,ol=width(arg[0]),width(arg[1]);lim,llim=H(0),L(0);checks=[ob<=lim,ol<=llim,d['loops']<=T(0)];extra=f'paired Euclid={d["loops"]}/{T(0)}'
            elif fn=='egcd':
                ob,lim=width(arg),euclidE(d['h']);checks=[ob<=lim,d['loops']<=euclidT(d['h'])];extra=f'divmod={d["loops"]}/{euclidT(d["h"])}'
            elif fn=='gso':
                _,_,H=gso(E,h,r,a,'replay');ob,lim=width(arg),H(0);checks=[ob<=lim]
            ok=all(checks);assert ok,(case,u,fn,d,ob,lim,ol,llim,extra);checked[fn]+=1
            locrows.append((case,d['seq'],fn,r,d['h'],d.get('l',''),ob,lim,ol,llim,d['loops'],extra,int(ok)))
            return tracer
        sys.settrace(tracer)
        try:s=sel.select(u)
        finally:sys.settrace(None)
        n,d=s.time.numerator,s.time.denominator
        assert 0<n<d and all(6*min(v*n%d,d-v*n%d)>=d for v in u),u
        assert expected is None or (expected,t)==(s.branch,s.time),(u,expected,t,s)
        assert not active
        agg.update(checked);rows.append((case,','.join(map(str,u)),width(u),s.branch,str(s.time),expected or '',str(t) if t is not None else '',1,len(locrows),origin))
        local.extend(sorted(locrows,key=lambda x:x[1]))
    tsv('replay.tsv',['case','input','raw_bit_length','actual_branch','actual_time','expected_branch','expected_time','closed_and_match','checked_local_calls','origin'],rows)
    tsv('local_replay.tsv',['case','call_id','function','rank','input_width','input_lift_width','output_width','output_limit','output_lift_width','output_lift_limit','loop_count','details','pass'],local)
    text='command: python3 -I -S -B recalc.py\nPython: '+sys.version.split()[0]+'\n'+f'new direct selector cases: {len(rows)}\nbranches: {dict(sorted(Counter(x[3] for x in rows).items()))}\nlocal checks: {len(local)}; {dict(sorted(agg.items()))}\nfailures: 0\nNo full loader or CL6/CL7 execution. Runtime/abstract primitive binding is conditional.\n'
    (ROOT/'replay.log').write_text(text)
    return len(rows),len(local)

def compare():
    # Compare independent counting/envelope conventions, not proof verdicts.
    rows=[('CP01 recalc.py affine W=2*max(b,2)+5','CP03 affine weights=b+1+ceil(log2 5)+2','b=8; identity starting basis',21,14,'Both upward bounds. CP03 separates row and basis widths; input U actual weight <=b. First geometry-width difference after common normalization.'),('CP01 lll T and proper-prefix potential','CP03 lll includes full invariant prefix','r=4, local b=8','3*T*r*(r-1)/2','3*X*r*(r+1)/2','CP03 different conservative potential; full determinant cancels in exact swap ratio.'),('CP01 svp C=G+10','CP03 fixed abs coefficient bounds','r=4','depends on GSO height',4,'CP03 uses reduced-basis Lovasz geometry; maximum integer coefficient bit length 4.'),('Q070 signed node caps','CP02/CP03 inclusive root','r=2,3,4','12,65,396','13,66,397','Same nonroot counts, +1 explicit root. No observed excess.'),('Q084-A00 section 1','CP03 independent signed Euclid and image bounds','lambda/L mapping','24lambda+8L+200;1512lambda+7956','local input-width recurrences','Q076 definitions absent from frozen package; do not identify lambda or L with b without binding.')]
    tsv('first_differences.tsv',['reference','new','domain','old','new_value','interpretation'],rows)

if __name__=='__main__':
    v=verify();E=generate();compare()
    if '--no-replay' not in sys.argv:replay()
    assert verify()==v
    print(f'input/reference hashes {v}; cost rows {len(E.rows)}; local bounds {len(E.meta)}')
    if '--no-replay' not in sys.argv:print((ROOT/'replay.log').read_text(),end='')
