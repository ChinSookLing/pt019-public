"""Q166 CP06: integrate archived candidate tables, bind frozen UMN, replay.
Standard library only. python3 -I -S -B recalc.py [--rebuild-cp05]
All frozen inputs read only. Outputs are root TSV files. No network.
"""
import ast,csv,hashlib,io,json,math,re,sys,zipfile,tempfile,subprocess
from pathlib import Path
from fractions import Fraction as F
from collections import Counter,defaultdict
ROOT=Path(__file__).resolve().parent; IN=ROOT/'inputs'
sys.dont_write_bytecode=True
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
BR=('finite','rank4','rank3-Z14','middle-babai','rank3','rank2','rank1')
STATUS='TEST/conditional candidate; abstract arithmetic, runtime excluded'
PIN='e1e0daeb2468f9c9a7883f45d655673ffde4a130138e48f330ef895d7c9e03c0'
class P:
    def __init__(self,*c):
        a=list(map(F,c)) or [F(0)]
        while len(a)>1 and not a[-1]:a.pop()
        self.c=tuple(a)
    @staticmethod
    def of(x):return x if isinstance(x,P) else P(x)
    def __getitem__(self,i):return self.c[i] if i<len(self.c) else F(0)
    def __add__(self,o):
        o=P.of(o);return P(*(self[i]+o[i] for i in range(max(len(self.c),len(o.c)))))
    __radd__=__add__
    def __mul__(self,o):
        o=P.of(o);r=[F(0)]*(len(self.c)+len(o.c)-1)
        for i,a in enumerate(self.c):
            for j,b in enumerate(o.c):r[i+j]+=a*b
        return P(*r)
    __rmul__=__mul__
    def __sub__(self,o):return self+(-1)*P.of(o)
    def __pow__(self,n):
        p=P(1)
        for _ in range(n):p=p*self
        return p
    def __call__(self,x):return sum((a*x**i for i,a in enumerate(self.c)),0)
    def __eq__(self,o):return self.c==P.of(o).c
    def text(self,var='b'):return '+'.join(str(a)+(('*'+var+('^'+str(i) if i>1 else '')) if i else '') for i,a in enumerate(self.c) if a) or '0'
    def coeff(self):return ','.join(str(self[i]) for i in range(5))
    def ceil(self):return P(*(math.ceil(a) for a in self.c))
    def pos(self):assert all(a>=0 for a in self.c);return self
B=P(0,1)
def parse(s):
    p=P(0)
    for t in s.split('+'):
        m=re.fullmatch(r'([0-9]+(?:/[0-9]+)?)(?:\*[abwxy](?:\^([0-9]+))?)?',t);assert m,t
        p+=F(m[1])*B**(int(m[2] or 1) if '*' in t else 0)
    return p

def coef(s):return P(*map(F,s.split(',')))
def pmax(ps):
    ps=list(ps);return P(*(max(p[i] for p in ps) for i in range(max(len(p.c) for p in ps))))
def A(h):return h+1
def M(h):return (h+1)**2
def G(h):return (2*h+3)*M(h)
def sha(b):return hashlib.sha256(b).hexdigest()
def tsvdata(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8')),delimiter='\t'))
def write(name,head,rows):
    with (ROOT/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head);w.writerows(rows)
def manifest(b):
    return [(h,p.lstrip('*').removeprefix('./')) for h,p in (l.split(maxsplit=1) for l in b.decode().splitlines() if l.strip())]
class Archive:
    def __init__(self,path):
        self.path=path;self.z=zipfile.ZipFile(path);assert self.z.testzip() is None,path
        files=[p for p in self.z.namelist() if not p.endswith('/')]
        assert all(not p.startswith('/') and '..' not in Path(p).parts for p in files)
        sums=[p for p in files if p=='SHA256SUMS' or p.count('/')==1 and p.endswith('/SHA256SUMS')]
        assert len(sums)==1,(path,sums);self.prefix=sums[0].removesuffix('SHA256SUMS')
        self.items=manifest(self.z.read(sums[0]));self.n=len(self.items)
        for h,p in self.items:assert sha(self.get(p))==h,(path,p)
    def get(self,p):return self.z.read(self.prefix+p.removeprefix('./'))
    def rows(self,p):return tsvdata(self.get(p))

def verify():
    rows=[]
    n=0
    for h,p in manifest((ROOT/'INPUT_SHA256SUMS').read_bytes()):
        assert sha((ROOT/p).read_bytes())==h,p;n+=1
    rows.append(('Q166 original manifest',n,'all byte digests match','PASS'))
    arcs={}
    for i in range(1,6):
        p=IN/'stages'/f'PT019-Q166-GPT-C-CP{i:02}.zip';arc=Archive(p);arcs[i]=arc
        # All stage base inputs are identical to this package's original freeze.
        for h,f in manifest(arc.get('INPUT_SHA256SUMS')):assert sha((ROOT/f).read_bytes())==h,(i,f)
        rows.append((p.name,arc.n,sha(p.read_bytes()),'PASS'))
    for p in sorted((IN/'supplements').glob('*.zip')):
        arc=Archive(p);rows.append((p.name,arc.n,sha(p.read_bytes()),'PASS'))
        if 'UMN' in p.name:
            for h,f in arc.items:assert sha((IN/'supplements/umn'/f).read_bytes())==h,f
        else:
            # Q076 embedded archive in CP04 must be identical.
            assert arcs[4].get('supplemental/'+p.name)==p.read_bytes()
    q162=Archive(IN/'stages/PT019-Q162-GPT-C-DELIVERY-v1.zip');rows.append((q162.path.name,q162.n,sha(q162.path.read_bytes()),'PASS'))
    umn=IN/'supplements/umn/q052/umn.py';assert sha(umn.read_bytes())==PIN
    assert PIN in (IN/'src/cl6/chain6_v8.py').read_text()
    assert 'import g7, umn' in (IN/'src/cl7/threefcl7.py').read_text()
    assert 'umn e1e0daeb' in (IN/'docs/PT019-M2-PATHTABLE-v1.3.md').read_text()
    with zipfile.ZipFile(next((IN/'a49/zip').glob('*.zip'))) as z:
        for name in ('selector.py','lattice.py','poly45.py','finite.json','Q109-NOTE.txt'):
            paths=[p for p in z.namelist() if p.rsplit('/',1)[-1]==name];assert len(paths)==1 and z.read(paths[0])==(IN/'a49'/name).read_bytes()
    rows.append(('A49 v2 inner zip',5,'member equality; v2 wrapper pin','PASS'))
    write('verification.tsv',['object','verified_items','digest_or_scope','status'],rows)
    return arcs,umn

def counts_and_finite(arcs):
    cp2,cp3,cp4=arcs[2],arcs[3],arcs[4]
    for file in ('call_counts.tsv','exit_counts.tsv','grid_counts.tsv','load_cost.tsv','finite_polynomials.tsv'):
        (ROOT/file).write_bytes(cp2.get(file))
    for file in ('svp_constants.tsv',):(ROOT/file).write_bytes(cp3.get(file))
    for file in ('branch_polynomials.tsv','branch_height.tsv','q084_mapping.tsv','q076_branch_caps.tsv'):(ROOT/file).write_bytes(cp4.get(file))
    rows=[]
    for r in cp2.rows('grid_counts.tsv'):
        k=int(r['k']);ds=list(map(int,r['denominators'].split(',')));v=sum(d**k for d in ds)
        assert v==int(r['points']) and 5*v==int(r['column_visits'])
        rows.append((r['site'],v,5*v,'sum d^k; <=5 columns per candidate','PASS'))
    for r in cp3.rows('svp_constants.tsv'):
        k=int(r['rank']);c=1;n=1
        # CP03 uses the Lovasz+size reduction lower bound s_i>=s_0/2^i.
        # Radius interval length <=2*sqrt(2^i); integer count <=floor(length)+1.
        widths=[math.isqrt(1<<(i+2))+1 for i in range(k)]
        assert widths==list(map(int,r['children_by_i_ascending'].split(',')))
        for v in reversed(widths):c*=v;n+=c
        co=[0]*k
        for i in range(k-1,-1,-1):
            u=1<<i;q=math.isqrt(u);co[i]=(sum(co[i+1:])+1)//2+q+(q*q<u)
        assert co==list(map(int,r['abs_coeff_bounds_i_ascending'].split(',')))
        assert n==int(r['node_total']) and n-1==int(r['Q070_registered_nonroot_cap'])
        rows.append((f'SVP rank {k}',n,n-1,'exact isqrt branching and coordinate recurrence; CP03 width premise','PASS'))
    data=json.loads((IN/'a49/finite.json').read_text());times=data['times'];masks=data['masks'];bad=0;maxd=0
    for j,(n,d) in enumerate(times):
        assert 0<n<d and math.gcd(n,d)==1;maxd=max(maxd,d)
    for vs,ms in masks.items():
        v=int(vs);m=int(ms,16);assert m.bit_length()<=len(times)
        for j,(n,d) in enumerate(times):
            r=v*n%d;bad+=((m>>j)&1)!=(6*min(r,d-r)>=d)
    assert (len(times),len(masks),maxd,bad)==(9789,146,876,0)
    rows.append(('finite mask bits',len(times)*len(masks),bad,'all stored bits vs exact closed predicate','PASS'))
    write('finite_grid_recheck.tsv',['object','count','secondary_count','basis','status'],rows)
    assert len(cp2.rows('call_counts.tsv'))==901 and len(cp4.rows('count_crosscheck.tsv'))==88
    return len(times)*len(masks)

def umn_cost(n):
    # a is magnitude bit width of A, not the A49 normalized b.
    a=B;rows=[]
    def add(loc,unit,kind,count,h,note):
        h=P.of(h);p=count*{'A':A,'M':M,'G':G}[kind](h);raw=2*h+1 if kind=='M' else h+1
        rows.append((loc,unit,kind,str(count),h.text('a'),raw.text('a'),p,note))
    add('umn.py:12-14','half-plane tests + sign', 'A',5*n,a+1,'up to 3 tests and 2 negations per row; atan2 separate')
    add('umn.py:18;9','line dedup determinants','M',2*(n-1),a,'at most n-1 calls to det')
    add('umn.py:18;9','line dedup subtract and compare','A',2*(n-1),2*a+1,'two products each <2^(2a); difference <2^(2a+1)')
    add('umn.py:20','minimum distinct lines check','A',1,P(3),'n<=6; container operations separate')
    add('umn.py:22','m=a+b coordinate sums','A',2,a+1,'m entries magnitude <2^(a+1)')
    add('umn.py:23;9','nonparallel determinants','M',2*n,a+1,'m vs original row, 2 products per row')
    add('umn.py:23;9','nonparallel subtract and compare','A',2*n,2*a+2,'det absolute <2^(2a+2)')
    add('umn.py:24','abs + negative sign','A',3,a+1,'2 abs and one negation')
    add('umn.py:24','gcd of positive magnitudes','G',1,a+1,'g>=1 on successful construct')
    add('umn.py:24','normal divisions','M',2,a+1,'exact integer quotients; signs preserved')
    add('umn.py:25','two-coordinate dot products','M',2*n,a+1,'two products, |w_i|<2^(a+1)')
    add('umn.py:25','dot sums','A',n,2*a+2,'|v_i|<2^(2a+2)')
    add('umn.py:26','nonzero assertions','A',n,2*a+2,'all n nonzero on success')
    return rows,sum((r[6] for r in rows),P(0))

def compose(arcs):
    cp4,cp5=arcs[4],arcs[5];newrows=[];base4=cp4.rows('a49_cost.tsv');base5=cp5.rows('a49_cost.tsv');assert len(base4)==2077 and len(base5)==180
    sums=defaultdict(lambda:P(0));n=0
    for r in base4:
        h=parse(r['priced_integer_bits']);p=parse(r['cost_polynomial']);assert p==parse(r['integer_A_count'])*A(h)+parse(r['integer_M_count'])*M(h)+parse(r['gcd_count'])*G(h)
        sums[r['path']]+=p;n+=1
    for r in cp4.rows('branch_polynomials.tsv'):
        e,s=r['exit'],r['scope'];p=coef(r['coefficients_c0_to_c4']);core=sums[e](B+2)+sums[e+'/raw_normalize']+sums[e+'/raw_core_close'];loader=core+sums[e+'/raw_loader'];common=loader+sums[e+'/raw_cl6_common']
        assert p=={'normalized_branch':sums[e],'core':core,'core+loader':loader,'CL6_dim1_3':common+sums[e+'/raw_cl6_dim1_3'],'CL6_dim4':common+sums[e+'/raw_cl6_dim4'],'prefix_to_plane_time':sums[e]}[s]
    for r in base4:
        newrows.append(('CP04',r['path'],'see branch_polynomials.tsv',r['frozen_location'],r['unit'],r['kind'],r['max_count'],r['operand_bits_bound'],r['raw_temp_bits_bound'],r['cost_polynomial'],r['constant'],r['growing'],r['variable'],r['status'],r['detail']))
    for r in base5:
        p=parse(r['cost_polynomial']);assert p==coef(r['coeff_c0_to_c4'])
        newrows.append(('CP05',r['exit'],r['entry']+' outer only',r['frozen_location'],r['unit'],r['kind'],r['max_count'],r['operand_bits_bound'],r['raw_temp_bits_bound'],r['cost_polynomial'],r['constant'],r['growing'],r['variable'],r['status'],r['detail']))
    uc={};ur=[]
    for N,n in ((6,5),(7,6)):
        rs,p=umn_cost(n);uc[N]=p
        for loc,unit,kind,count,h,raw,c,note in rs:
            row=('CP06',f'N{N} rank2 UMN','success prefix only',loc,unit,kind,count,h,raw,c.text('a'),str(c[0]),(c-P(c[0])).text('a'),'a=matrix entry bit width',STATUS,note)
            newrows.append(row);ur.append(row)
        for loc,unit,count,cost,note in [('umn.py:14','float conversions + atan2',str(n),'C_angle(n,a)','requires actual float conversion + angle-order domain; not integer polynomial'),('umn.py:17','sort angle, tuple tie-break','1','C_sort(n,a)','actual implementation binding; no exact angular comparison assumed'),('umn.py:11-27','container/object/iteration','1','C_umn_runtime(n,a)','implementation dependent; separate from integer primitives')]:
            row=('CP06',f'N{N} rank2 UMN','success prefix only',loc,unit,'PARAM',count,'a / float','not priced',cost,'not priced','parameter','a=matrix entry bit width','OPEN runtime/domain',note);newrows.append(row);ur.append(row)
    header=['stage','path_or_exit','scope','frozen_location','unit','kind','max_count','operand_bits_bound','raw_temp_bits_bound','cost_formula','constant','growing','variable','status','detail']
    write('a49_cost.tsv',header,newrows);write('umn_primitive_cost.tsv',header,ur)
    # Retain CP05 tables verbatim. These are alternative scopes, not rows to sum.
    (ROOT/'p6_nonplane.tsv').write_bytes(cp5.get('p6_nonplane.tsv'))
    (ROOT/'composition_polynomials.tsv').write_bytes(cp5.get('composition_polynomials.tsv'))
    for f in ('layer_substitutions.tsv','family_routes.tsv','w6_adapters.tsv','alpha_crosscheck.tsv','q160_constant_checks.tsv','scope_ledger.tsv','first_differences.tsv'):(ROOT/f).write_bytes(cp5.get(f))
    old=cp5.rows('composition_polynomials.tsv');assert len(old)==103
    def get(kind,N,d,exit=None,scope=None):
        r=[r for r in old if r['kind']==kind and int(r['N'])==N and r['dim_L']==str(d) and (exit is None or r['exit']==exit) and (scope is None or r['scope']==scope)]
        assert len(r)==1,(kind,N,d,exit,scope,len(r));return coef(r[0]['exact_coeff_c0_to_c4'])
    cert={e:get('W6-exit',7,'any',e,'certify') for e in BR};env=pmax(cert.values());assert env==get('W6-envelope',7,'any','max','certify')
    fams=cp5.rows('family_routes.tsv');bind=[];updates=[];height=[]
    def reg(kind,N,d,branch,var,p,note):
        p.pos();assert len(p.c)<=5;updates.append((kind,N,d,branch,var,p.coeff(),p.ceil().coeff(),str(p[0]),(p-P(p[0])).text(var),STATUS,note))
    for r in fams:
        N,d=int(r['N']),int(r['dim_L']);n=N-1;la=r['rank2_LA_log_bound'];known=la!='not priced'
        # a<=LA+1; raw velocity bit length <=2LA+3 directly from real log bound.
        la=parse(la) if known else None;av=la+1 if known else B;wv=2*la+3 if known else 2*B+2;var='x' if known else 'a'
        scope='Q160 LH/BC submitted' if known else 'local actual A height parameter; upstream not priced'
        height.append((N,d,n,var,av.text(var),wv.text(var),'<=max(w2,3) after gcd/pad; finite <=8','one successful construct only',scope))
        up=uc[N](av)
        reg('UMN-rank2-integer-prefix',N,d,'all',var,up,'angle/sort/runtime separate; L14 success required; before centre')
        if N==6:
            if known:
                p=get('P6-partial',6,d,'max')+up;reg('P6-accounted-plus-UMN-prefix',6,d,'max','x',p,'only adds integer construct; remaining F5,theta,rho,threshold,entry etc OPEN; no double count')
            continue
        ps=[]
        for e in BR:
            w6=cert[e](wv);p=w6+up;ps.append(p)
            bind.append((d,e,var,av.text(var),wv.text(var),w6.coeff(),up.coeff(),p.coeff(),p.ceil().coeff(),scope+'; success domain; no plane endpoint'))
            reg('W6-rank2-extra-with-UMN',7,d,e,var,p,'construct once + W6 certify once, nonplane')
        p=pmax(ps);assert p==env(wv)+up or all(p[i]<=(env(wv)+up)[i] for i in range(5))
        reg('W6-rank2-extra-with-UMN',7,d,'max',var,p,'coefficient envelope across 7 exits; only if rank2 reached')
        if known:
            reg('P7-nonplane-accounted-plus-rank2',7,d,'max','x',get('P7-nonplane',7,d,'max')+p,'all visited W6 nonplane; adds rank2 once; rank2 DOM/rho/threshold and final endpoint still OPEN')
    write('umn_height_mapping.tsv',['N','dim_L','rows','variable','matrix_width_upper','raw_v_width_upper','normalized','multiplicity','status'],height)
    write('w6_rank2_bindings.tsv',['dim_L','exit','variable','matrix_width_upper','raw_v_width_upper','W6_coeff_c0_to_c4','UMN_integer_coeff_c0_to_c4','combined_coeff_c0_to_c4','combined_integer_ceil','conditions'],bind)
    write('cp06_composition.tsv',['kind','N','dim_L','exit','variable','exact_coeff_c0_to_c4','integer_ceil_coeff_c0_to_c4','constant','growing','status','note'],updates)
    gaps=[]
    for r in cp5.rows('scope_ledger.tsv'):
        if r['path']=='6.9 pre':
            r['treatment']='PARTIAL: CP06 integer UMN prefix priced separately'
            r['count_or_overlap']='one construct before F5; same pin for CL6 and CL7'
            r['gap']='F5/time/theta/rho/threshold and angle/sort/runtime remain; not whole rank2 cost'
        if r['path']=='7.6':
            r['term']='W6_certify(w2) + integer UMN prefix'
            r['treatment']='CP06 success-domain mapped, separate once'
            r['gap']='w2<=2a+2 or <=2LA+3 (LH/BC conditional); d4/5 local a; angle domain and upstream/endpoint remain'
        gaps.append(tuple(r.values()))
    gaps.append(('UMN angle','umn.py:14,17,23','C_angle+C_sort+C_umn_runtime','OPEN domain/runtime','5 or 6 float calls and one sort; synthetic failure tests','need input range and angle-order guarantee for actual chain; not a claim of reachable full-chain failure'))
    write('scope_ledger_cp06.tsv',['path','source','term','treatment','count_or_overlap','gap'],gaps)
    diff=[tuple(r.values()) for r in cp5.rows('first_differences.tsv')]
    diff.extend([('CP05 scope ledger 7.6','supplement q052/umn.py:22-25','rank2 mapping','w2<=LA+omega+2; omega open','w2<=2a+2 or 2LA+3','source bound on successful construct; original CP05 retained'),('CP05 rank2 mapping','umn.py:14,17,23','first remaining implementation premise','source absent','atan2 float conversion and ordering; integer proof conditional on success','synthetic near-collinear and overflow observations; no full-chain reachability established'),('CP05 13 TSV','CP06 optional rebuild','exact archived table reproduction','13 prior tables','13/13 byte equality on 3.13.5 in delivery QA','no external reviewer report received')])
    write('first_differences_cp06.tsv',['reference','new_source','scope','previous','current','interpretation'],diff)
    return len(newrows),len(ur),len(bind),len(updates)

def extract(path,names,env):
    t=ast.parse(path.read_text(),filename=str(path));nodes=[n for n in t.body if isinstance(n,ast.FunctionDef) and n.name in names];assert {n.name for n in nodes}==set(names)
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(path),'exec'),env);return env

def replay(arcs,umn):
    ue=extract(umn,['det','construct'],{'math':math});con=ue['construct'];det=ue['det']
    sys.path.insert(0,str(IN/'a49'));import selector
    ce=extract(IN/'loader/cl7load.py',['_cert'],{'Fraction':F,'CL7Gap':ValueError});trace=[]
    class CL:
        def a49_select(self,u):
            s=selector.select(tuple(u));assert type(s) is selector.Selection;ce['_cert']([abs(x) for x in u],s.time,6);trace.append((tuple(u),s.branch,s.time));return s
    env=extract(IN/'src/cl7/cl7bind.py',['nrm','a49_w6','w6_time'],{'F':F,'math':math,'CNT':Counter(),'REC':[],'MAXIN':defaultdict(int),'A49Domain':ValueError,'CL':CL()})
    def width(v):return max(1,abs(v).bit_length())
    def mat(S):return ';'.join(','.join(map(str,r)) for r in S)
    def vec(v):return ','.join(map(str,v))
    def closed(v,t):
        a,D=t.numerator,t.denominator;return 0<a<D and all(6*min((a*x)%D,D-(a*x)%D)>=D for x in v)
    picks={}
    for r in arcs[4].rows('replay.tsv'):
        v=tuple(sorted(set(abs(int(x)) for x in r['speeds'].split(','))));e=r['branch']
        if len(v)!=5 or e not in BR:continue
        key=(max(v).bit_length(),v)
        if e not in picks or key<picks[e][0]:picks[e]=(key,v,F(r['time']))
    assert set(picks)==set(BR)
    out=[]
    for e in BR:
        _,v,t0=picks[e];k=v[0];S=[(k,1),(-k,1)]+[(-j,1) for j in v[1:]]
        for sc in (1,(1<<129)+17):
            Z=[(x*sc,y*sc) for x,y in S];a=max(width(q) for r in Z for q in r);w,vals=con(Z)
            assert w==(-1,0) and tuple(vals)==(-k*sc,k*sc,*(j*sc for j in v[1:]))
            assert max(map(width,w))<=a+1 and max(map(width,vals))<=2*a+2 and math.gcd(*w)==1 and len(set(map(abs,vals)))<=5
            prev=len(trace);t=env['w6_time'](vals,'certify');assert len(trace)==prev+1
            U,br,tn=trace[-1];assert br==e and t==t0/sc and closed(vals,t) and closed(U,tn)
            out.append((e,'synthetic matrix from CP04 speeds',mat(Z),a,vec(w),max(map(width,w)),vec(vals),max(map(width,vals)),2*a+2,br,str(t),'PASS','actual construct + extracted W6 wrapper + selector/_cert; not full chain'))
    # CL6 bound only: no F5int module in this task.
    for sc in (1,(1<<63)+17):
        Z=[(1*sc,1*sc),(-1*sc,1*sc),(-2*sc,1*sc),(-3*sc,1*sc),(-5*sc,1*sc)];a=max(width(q) for r in Z for q in r);w,v=con(Z);assert len(set(map(abs,v)))<=4 and max(map(width,w))<=a+1 and max(map(width,v))<=2*a+2
        out.append(('CL6-prefix','synthetic rank2 five rows',mat(Z),a,vec(w),max(map(width,w)),vec(v),max(map(width,v)),2*a+2,'not run','','PASS','construct only; F5 absent'))
    # Negative tests for actual frozen L14/L23; no claim of full-chain reachability.
    m=1<<60;Z=[(m,m-1),(m+1,m+3),(2*m+1,2*m+2),(1,2),(1,3),(1,4)]
    assert det(Z[0],Z[2])>0 and det(Z[2],Z[1])>0 and tuple(x+y for x,y in zip(Z[0],Z[1]))==Z[2]
    a=max(width(q) for r in Z for q in r);outcome='success'
    try:con(Z)
    except AssertionError as e:outcome='AssertionError: '+str(e)
    out.append(('angle-tie','synthetic near-collinear',mat(Z),a,'','','','',2*a+2,'not called','',outcome,'platform-specific observation; no chain reachability established; L23'))
    m=1<<1100;Z=[(m,1),(-m,1),(-2,1),(-3,1),(-4,1),(-5,1)];a=max(width(q) for r in Z for q in r);outcome2='success'
    try:con(Z)
    except OverflowError as e:outcome2='OverflowError: '+str(e)
    out.append(('angle-overflow','synthetic large integer',mat(Z),a,'','','','',2*a+2,'not called','',outcome2,'platform-specific observation; no chain reachability established; L14'))
    write('replay.tsv',['case','origin','matrix_A','a','w','observed_w_bits','v','observed_v_bits','v_bound','A49_exit','time','result','scope'],out)
    return 14,2,outcome,outcome2

def stage_rebuild(arc):
    # Optional independent rerun of CP05 original script in scratch, not archive.
    with tempfile.TemporaryDirectory(prefix='q166cp05-') as tmp:
        arc.z.extractall(tmp);d=Path(tmp)/arc.prefix
        p=subprocess.run([sys.executable,'-I','-S','-B','recalc.py'],cwd=d,capture_output=True,text=True,timeout=180);assert p.returncode==0,p.stderr
        files=[f for _,f in arc.items if f.endswith('.tsv') and '/' not in f]
        for f in files:assert (d/f).read_bytes()==arc.get(f),f
        print('CP05 rerun TSV byte equality:',len(files))

def main():
    arcs,umn=verify();bits=counts_and_finite(arcs);n,u,w,c=compose(arcs);r,p,tie,over=replay(arcs,umn)
    if '--rebuild-cp05' in sys.argv:stage_rebuild(arcs[5])
    txt=(f'Python {sys.version.split()[0]}\ncommand: python3 -I -S -B recalc.py\nAll archived manifests and original byte pins checked.\n'
         f'finite mask bits independently checked: {bits}\nCP04 primitive sums 2077/2077; 37 branch polynomials exact; CP05 180 outer rows, 103 compositions retained.\n'
         f'integrated cost rows={n}; UMN rows={u}; W6 rank2 per-exit bindings={w}; new composition rows={c}\n'
         f'new successful UMN->W6 direct replays={r}; CL6 construct-only={p}\nnegative angle tie: {tie}\nnegative angle overflow: {over}\n'
         'TEST/conditional candidates only. No loader/full chain or external team audit claimed. WEB OFF.\n')
    (ROOT/'replay.log').write_text(txt);print(txt,end='')
if __name__=='__main__':main()
