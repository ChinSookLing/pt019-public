"""PT019-Q166 GPT-C CP05. Standard-library exact arithmetic, WEB OFF.
Run: python3 -I -S -B recalc.py. No frozen file writes.
Reuses CP04 candidate arithmetic and Q160 submitted layer forms, separately.
"""
import ast, csv, hashlib, importlib.util, math, re, sys, types, zipfile
from pathlib import Path
from fractions import Fraction as F
from collections import Counter, defaultdict
ROOT=Path(__file__).resolve().parent
IN=ROOT/'inputs'
sys.dont_write_bytecode=True
if hasattr(sys,'set_int_max_str_digits'): sys.set_int_max_str_digits(0)
BR=('finite','rank4','rank3-Z14','middle-babai','rank3','rank2','rank1')
PLANES=('plane-middle-prefix','plane-low-prefix')
STATUS='TEST/candidate abstract arithmetic; CP04 propagation; runtime excluded'
class P:
    def __init__(self,*c):
        self.c=tuple(F(x) for x in c) or (F(0),)
        while len(self.c)>1 and self.c[-1]==0:self.c=self.c[:-1]
    @staticmethod
    def of(x):return x if isinstance(x,P) else P(x)
    def __getitem__(self,i):return self.c[i] if i<len(self.c) else F(0)
    def __add__(self,o):
        o=P.of(o);return P(*(self[i]+o[i] for i in range(max(len(self.c),len(o.c)))))
    __radd__=__add__
    def __sub__(self,o):return self+(-1)*P.of(o)
    def __mul__(self,o):
        o=P.of(o);c=[F(0)]*(len(self.c)+len(o.c)-1)
        for i,a in enumerate(self.c):
            for j,b in enumerate(o.c):c[i+j]+=a*b
        return P(*c)
    __rmul__=__mul__
    def __pow__(self,k):
        q=P(1)
        for _ in range(k):q=q*self
        return q
    def __call__(self,x):return sum((c*x**i for i,c in enumerate(self.c)),0)
    def __eq__(self,o):return self.c==P.of(o).c
    def __str__(self):return '+'.join(str(x)+(f'*b^{i}' if i>1 else '*b' if i else '') for i,x in enumerate(self.c) if x) or '0'
    def ceil(self):return P(*(math.ceil(c) for c in self.c))
    def coeff(self):return ','.join(str(self[i]) for i in range(5))
    def positive(self):assert all(c>=0 for c in self.c),self;return self
B=P(0,1)
def pmx(*ps):
    ps=[P.of(p).positive() for p in ps];return P(*(max(p[i] for p in ps) for i in range(max(len(p.c) for p in ps))))
def parse(s):
    q=P(0)
    for term in s.split('+'):
        m=re.fullmatch(r'([0-9]+(?:/[0-9]+)?)(?:\*[bw](?:\^([0-9]+))?)?',term)
        assert m,term
        i=int(m[2] or 1) if '*' in term else 0
        q+=F(m[1])*B**i
    return q

def read(file):
    with (ROOT/file).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def write(file,h,rows):
    with (ROOT/file).open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(h);w.writerows(rows)
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def verify_list(f):
    rows=(ROOT/f).read_text().splitlines()
    for r in rows:
        h,p=r.split(maxsplit=1);assert sha(ROOT/p.lstrip('*'))==h,p
    return len(rows)
def verify():
    n=verify_list('INPUT_SHA256SUMS');r=verify_list('REFERENCE_SHA256SUMS')
    parent={}
    for line in (ROOT/'reference_cp04/SHA256SUMS').read_text().splitlines():
        h,p=line.split(maxsplit=1);parent[p.removeprefix('./')]=h
    for path in sorted((ROOT/'reference_cp04').iterdir()):
        if path.name!='SHA256SUMS':assert sha(path)==parent[path.name],path.name
    for path in sorted((ROOT/'reference_cp02').iterdir()):assert sha(path)==parent['reference_cp02/'+path.name],path.name
    with zipfile.ZipFile(next((IN/'a49/zip').glob('*.zip'))) as z:
        for name in ('selector.py','lattice.py','poly45.py','finite.json','Q109-NOTE.txt'):
            member=[p for p in z.namelist() if p.rsplit('/',1)[-1]==name];assert len(member)==1 and z.read(member[0])==(IN/'a49'/name).read_bytes(),name
    return n,r

def import_q160():
    spec=importlib.util.spec_from_file_location('frozen_bc160',IN/'src/q160/bc160.py');q=importlib.util.module_from_spec(spec);spec.loader.exec_module(q)
    # Independently check every rational logarithm upper bound by integer powers.
    # log_base(x) <= p/q iff x^q <= base^p, after clearing denominators.
    args={'log2_3':(3,1,2,1),'log2_3_2':(3,2,2,1),'inv_log2_4_3':(2,1,4,3),
          'log3_2':(2,1,3,1),'log2_5_4':(5,4,2,1),'log2_5':(5,1,2,1),'log2_6':(6,1,2,1)}
    checks=[]
    for k,(a,d,c,e) in args.items():
        v=q.RATIONAL[k];p,r=v.numerator,v.denominator
        assert a**r*e**p<=d**r*c**p,k
        checks.append((k,str(v),f'{a}^{r}*{e}^{p} <= {d}^{r}*{c}^{p}','PASS (integer powers)'))
    q.check_phi();checks.append(('PHI(beta)','0..49','integer expansion equality','PASS'))
    write('q160_constant_checks.tsv',['constant','rational_upper','exact_test','status'],checks)
    return q

def qpoly(x):return P(*x.c) if hasattr(x,'c') else P(x)
def asq(q,p):return q.P(p.c)
def cp04_reconstruct():
    costs=defaultdict(lambda:P(0))
    for row in read('reference_cp04/a49_cost.tsv'):
        p=parse(row['cost_polynomial']);p.positive();h=parse(row['priced_integer_bits']);
        assert p==parse(row['integer_A_count'])*A(h)+parse(row['integer_M_count'])*M(h)+parse(row['gcd_count'])*G(h),(row['path'],row['frozen_location'])
        assert p[0]==F(row['constant']) and p-P(p[0])==parse(row['growing'])
        costs[row['path']]+=p
    old={};cross=[]
    for row in read('reference_cp04/branch_polynomials.tsv'):
        e,s=row['exit'],row['scope'];p=P(*map(F,row['coefficients_c0_to_c4'].split(',')))
        n=costs[e];core=n(B+2)+costs[e+'/raw_normalize']+costs[e+'/raw_core_close']
        loader=core+costs[e+'/raw_loader'];common=loader+costs[e+'/raw_cl6_common']
        cand={'normalized_branch':n,'core':core,'core+loader':loader,'CL6_dim1_3':common+costs[e+'/raw_cl6_dim1_3'],
              'CL6_dim4':common+costs[e+'/raw_cl6_dim4'],'prefix_to_plane_time':n}[s]
        assert cand==p,(e,s)
        assert all(p(v)==F(row[f'eval_{v}']) for v in (8,32,128))
        old[e,s]=p;cross.append((e,s,p.coeff(),cand.coeff(),'PASS'))
    assert len(old)==37
    write('cp04_crosscheck.tsv',['exit','scope','frozen_coeff_c0_to_c4','independent_sum_c0_to_c4','status'],cross)
    return old,costs

# CP03/CP04 inherited wider candidate arithmetic (not Q160's submitted Phi).
def A(h):return h+1
def M(h):return (h+1)**2
def G(h):return (2*h+3)*M(h)
def Fslot(h):
    r=2*h+3;return 4*G(r)+12*M(r)+12*A(r)

def outer_components(e,site):
    # B=w: max width of original <=6 nonzero vals.  b (S2 width) <= max(w,3) <= w+2.
    # For finite use fixed s=8; for plane conditional Q157 bound, s+34 or s+58.
    w=B;s=P(8) if e=='finite' else w+2
    t=P(10) if e=='finite' else s+34 if e=='plane-middle-prefix' else s+58 if e=='plane-low-prefix' else 2*s+7
    norm='g2cl7:36-43' if site=='w6' else 'cl7bind:73-88'
    ck='g2cl7:45' if site=='w6' else 'cl7bind:90'
    sc='g2cl7:46' if site=='w6' else 'cl7bind:91'
    fin='g2cl7:30-31,47' if site=='w6' else 'cl7bind:58-59,92'
    # r=6 original coordinates; gcd fold over <=5 distinct values. Comparisons use fixed-size
    # pairwise envelope (containers/implementation and history-dependent counters separate).
    rows=[]
    def add(loc,label,n,h,kind,desc):
        n=P.of(n);h=P.of(h)
        raw=2*h+3 if kind=='F' else 2*h+1 if kind=='M' else h+1
        price={'A':A,'M':M,'G':G,'F':Fslot}[kind](h)*n
        rows.append((e,site,loc,label,kind,str(n),str(h),str(raw),str(price),price.coeff(),str(price[0]),str(P(0,*price.c[1:])),STATUS,desc,price))
    add(norm,'raw normalization gcd folds',5,w,'G','<=5 distinct |v|; initial gcd(0,s) included')
    add(norm,'raw normalization divisions',5 if site=='w6' else 10,w,'M','cl7bind L87 can repeat up to five divisions')
    add(norm,'abs, checks, padding, fixed comparison envelope',150,w+3,'A','<=6 original, <=5 distinct; <=5 fill candidates; fixed-list comparisons; runtime separate')
    add('cl7bind:63-65','S2 domain gcd folds',5,s,'G','one multiargument gcd expanded into <=5 folds; selector repeats its own normalization separately')
    add('cl7bind:62-65','S2 domain checks',24,s+1,'A','five exact types, length, positivity, four adjacent comparisons; object/runtime separate')
    add(ck,'S2 five closed integer checks: multiply/divide/mod',25,s+t+3,'M','per coord two a*x, two mod, times 6')
    add(ck,'S2 five closed integer checks: subtract/min/compare',15,s+t+3,'A','per coord D-r, min, compare >=; duplicate mod as frozen')
    add(sc,'scale denominator product',1,t+w+1,'M','D*g; g width <=w')
    add(sc,'reduced scaled Fraction',1,t+w+1,'F','F(a,D*g); numerator cannot grow; denominator <=D*g')
    add(fin,'original six values nrm and closed check',42,t+2*w+10,'F','each: multiply, floor, subtract, 1-x, min compare, F(1,6), >=; reduced product <=t+w, raw floor subtraction conservatively widened')
    return rows,s,t,sum((r[-1] for r in rows),P(0))

def plane_partial(e,site,old,costs):
    # Optional partial arithmetic accounting for mixed ZR paths.  Poly45 cost is old Q160.
    # No pricing of plane_time coordinates/primitive assert (L107-108) in this checkpoint.
    outer,s,t,oc=outer_components(e,site)
    # CP04 geometric normalization is identical for all non-finite exits.
    # Actual core input is primitive S2, but use the generic normalization bound.
    norm=costs['rank4/raw_normalize'](s)
    h=s+t+3
    close=Fslot(t+2)+15*(A(h)+M(h))+5*A(s)+17*A(h)+25*M(h)
    prefix=old[e,'prefix_to_plane_time'](s)
    return (prefix+norm+close+oc).positive(),s,t

def generate(q,old,costs):
    rows=[];endpoint={};w6={};outerrows=[];adapter=[];layerrows=[];famrows=[];evalrows=[];scope=[]
    def reg(kind,N,dim,branch,scope_name,variable,p,note):
        p=P.of(p).positive();assert len(p.c)<=5
        c=p.ceil();rows.append((kind,N,dim,branch,scope_name,variable,p.coeff(),c.coeff(),str(c[0]),str(P(0,*c.c[1:])),note,STATUS if kind!='Q160-original' else 'Q160 LH/BC submitted; exact reproduction'))
        if kind in ('delta6','P6-partial','P7-nonplane','P7-mixed-partial','Q160-original','W6-envelope'):
            for b in (8,32,64,128,1024):evalrows.append((kind,N,dim,branch,scope_name,variable,b,str(c(b)),len(str(c(b)))))
        return p
    # Per nonplane exit and actual CL6 d-family. x = b0=log2 max u, not b=normalized bit_length.
    for group,src in [('1-3','CL6_dim1_3'),('4','CL6_dim4')]:
        ps=[]
        for e in BR:
            p=old[e,src](B+1);ps.append(p)
            reg('delta6-exit',6,group,e,'6.9 single endpoint','x=log2 max original u',p,'CP04 '+src+'(w=x+1); exactly one endpoint if threshold permits; no pre-certify2')
        endpoint[group]=pmx(*ps)
        reg('delta6',6,group,'max','6.9 nonplane increment','x=log2 max original u',endpoint[group],'coefficient-wise max, nonnegative x; 0 if no A49 call')
    all6=pmx(*endpoint.values());reg('delta6',6,'1-4','max','6.9 all endpoint shapes','x=log2 max original u',all6,'increment only; not entire P6; distinct d=4 single-delete wrapper')
    for site in ('w6','certify'):
        ps=[]
        for e in BR:
            rr,s,t,oc=outer_components(e,site);outerrows+=rr
            core=old[e,'core+loader'](s);p=core+oc;w6[e,site]=p;ps.append(p)
            adapter.append((site,e,str(s),str(t),str(t+B),str(core),str(oc),p.coeff(),'<=1 call; core+loader includes repeated selector normalization and two S2 certificates; outer adds third S2 and original nrm'))
            reg('W6-exit',7,'any',e,site,'w=original v bit width',p,'CP04 core+loader(s)+outer, s<=w+2 or finite s<=8')
        w6['max',site]=pmx(*ps)
        reg('W6-envelope',7,'any','max',site,'w=original v bit width',w6['max',site],'coefficient-wise max over mutually exclusive exits; no plane_time')
    # Optional plane partial: same wrapper overhead, normalize, prefix and core/loader closure; rule separately in Q160.
    for site in ('w6','certify'):
        for e in PLANES:
            rr,_,_,_=outer_components(e,site);outerrows+=rr
            p,s,t=plane_partial(e,site,old,costs);w6[e,site]=p
            reg('W6-plane-partial',7,'any',e,site,'w=original v bit width',p,'Q157 conditional D; includes prefix + normalize + outer/inner closure, excludes selector L107-109 coordinates/gcd/rule; not complete plane cost')
    # Verify Q160 exact family and aggregate polynomials; never run its floating display/check_constants.
    txt=(IN/'src/q160/bc.out').read_text()
    oldvals=[list(map(int,ast.literal_eval(m))) for m in re.findall(r'integer ceilings of the coefficients \(b\^0\.\.b\^4\): (\[[^\n]+\])',txt)]
    assert len(oldvals)==2
    baselines={};n6=[];n7np=[];n7mix=[];n7orig=[];n6orig=[]
    for N,Ds in ((6,(1,2)),(7,(1,2,3))):
        for d in Ds:
            total,layers,r0=q.chain(N,d);p=qpoly(total);baselines[N,d]=p
            reg('Q160-original',N,d,'all','rank>=3 subtotal','x=log2 max original u',p,'frozen bc160.chain; rank2 endpoint excluded; submitted LH/BC')
            (n6orig if N==6 else n7orig).append(p)
            finalLa=None;finalLx=None
            if N==6:
                inc=endpoint['1-3'];part=p+inc;n6.append(part)
                reg('P6-partial',6,d,'max','Q160 rank>=3 + 6.9 nonplane','x=log2 max original u',part,'one endpoint at most, not every layer; plus named missing upstream/pre/runtime terms')
            else:
                oldplane=P(0);newnp=P(0);newmix=P(0)
            for r,parts,info,La,Lx in layers:
                L=qpoly(La);X=qpoly(Lx);LV=qpoly(info['LV']);W=LV+1
                # W = real polynomial upper on integer width, no ceiling needed since floor(log2 V)+1<=LV+1.
                _,nextLa,nextLx,_=q.layer(N,r,La,Lx,q.B);finalLa=qpoly(nextLa);finalLx=qpoly(nextLx)
                if N==6:
                    layerrows.append((N,d,r,str(L),str(X),str(LV),str(W),'0','0','0','0','F5 only; A49 calls 0',str(finalLa),str(finalLx)))
                else:
                    oldp=qpoly(q.comp_a49_plane(asq(q,LV)));n=w6['max','w6'](W)
                    pm=pmx(*(w6[e,'w6'](W) for e in PLANES))
                    # Old comp_a49_plane already max over two rule costs. Retain it once if considering a plane alternative.
                    mixed=pmx(n,oldp+pm)
                    oldplane+=oldp;newnp+=n;newmix+=mixed
                    layerrows.append((N,d,r,str(L),str(X),str(LV),str(W),oldp.coeff(),n.coeff(),pm.coeff(),mixed.coeff(),'1 W6 at this visited rank; rule retained once only for plane; L107-108 missing',str(finalLa),str(finalLx)))
                    for e in BR:
                        reg('W6-layer-exit',7,d,e,f'r={r} W6','x=log2 max original u',w6[e,'w6'](W),'W6_e(LV+1) from Q160 comp_centre; LH/BC submitted')
            if N==6:
                famrows.append((N,d,r0,len(layers),0,1,str(finalLa),str(finalLx),'A49 endpoint L246 only if rank2 threshold; pre L238-241 excluded'))
            else:
                base=(p-oldplane).positive();np=base+newnp;mix=base+newmix;n7np.append(np);n7mix.append(mix)
                reg('P7-removed-poly',7,d,'none','Q160 subtotal minus old poly45','x=log2 max original u',base,'coefficient subtraction before rounding; original total retained')
                reg('P7-nonplane',7,d,'max','rank>=3 layers all W6 nonplane','x=log2 max original u',np,'old poly45 removed then new W6 nonplane per layer; rank2 extra separate')
                reg('P7-mixed-partial',7,d,'max','rank>=3 layers mixed','x=log2 max original u',mix,'old poly45 once inside plane alternative; add missing L107-108 and plane runtime; rank2 extra separate')
                famrows.append((N,d,r0,len(layers),len(layers),1,str(finalLa),str(finalLx),'rank2 may be reached; separate W6 certify(w2); w2<=L_A_final+omega+2 conditional on actual umn.construct w width omega'))
    for N,ps,expect in ((6,n6orig,oldvals[0]),(7,n7orig,oldvals[1])):
        mx=pmx(*ps);assert [int(mx.ceil()[i]) for i in range(5)]==expect,(N,mx.ceil())
        reg('Q160-original',N,'max','all','rank>=3 original envelope','x=log2 max original u',mx,'exact coefficient ceilings match frozen bc.out 5/5')
    reg('P6-partial',6,'1-2','max','Q160 subtotal + nonplane endpoint','x=log2 max original u',pmx(*n6),'family max; missing pre and baseline scope limitations remain')
    # d=3/4 start at rank2; Q160 supplies no corresponding upstream total.
    for d,g in ((3,'1-3'),(4,'4')):
        reg('P6-partial',6,d,'max','6.9 endpoint only','x=log2 max original u',endpoint[g],'not full family cost; add E6_entry_d + E6_pre_d; no Q160 rank>=3 base')
        famrows.append((6,d,2,0,0,1,'not priced','not priced','direct rank2; d=4 fixed single-delete; upstream separate'))
    reg('P7-nonplane',7,'1-3','max','rank>=3 all W6 nonplane','x=log2 max original u',pmx(*n7np),'conditional Q160 baseline with replacement; add W6 certify(w2) only if reach rank2')
    reg('P7-mixed-partial',7,'1-3','max','rank>=3 mixed','x=log2 max original u',pmx(*n7mix),'partial accounting; add missing plane coordinates/gcd/runtime; rank2 endpoint excluded')
    for d in (4,5):famrows.append((7,d,2,0,0,1,'not priced','not priced','dispatch7:43-50 -> certify; one W6 on actual v, w2 independent; upstream rank2 costs missing'))
    # Explicit rank2 W6 upper as function of actual v width, separate from upstream construct.
    reg('W6-rank2-extra',7,'1-5','max','7.6 rank2 centre','w2=original v bit width',w6['max','certify'],'only if reach rank2; one W6 before threshold, both LR2-SQ and R7; missing umn.construct map')
    write('a49_cost.tsv',['exit','entry','frozen_location','unit','kind','max_count','operand_bits_bound','raw_temp_bits_bound','cost_polynomial','coeff_c0_to_c4','constant','growing','status','detail','variable'],[(*r[:-1],'w=original v bit width; b in expressions denotes w') for r in outerrows])
    write('w6_adapters.tsv',['entry','exit','s_normalized_width_bound','t0_width_bound','scaled_t_width_bound','cp04_core_loader_cost','new_outer_cost','total_coeff_c0_to_c4','coverage'],adapter)
    write('composition_polynomials.tsv',['kind','N','dim_L','exit','scope','variable','exact_coeff_c0_to_c4','integer_ceil_coeff_c0_to_c4','constant','growing','note','status'],rows)
    write('p6_nonplane.tsv',['kind','N','dim_L','exit','scope','variable','exact_coeff_c0_to_c4','integer_ceil_coeff_c0_to_c4','constant','growing','note','status'],[r for r in rows if r[1]==6])
    write('polynomial_eval.tsv',['kind','N','dim_L','exit','scope','variable','input','upper_value_exact','decimal_digits'],evalrows)
    write('layer_substitutions.tsv',['N','dim_L','rank_r','LA_log_bound','Lx_log_bound','LV_log_bound','raw_v_width_upper','old_poly45_coeff','new_W6_nonplane_max_coeff','plane_prefix_adapter_partial_coeff','mixed_accounted_max_coeff','multiplicity_scope','next_LA','next_Lx'],layerrows)
    write('family_routes.tsv',['N','dim_L','top_rank','max_ZR_layers','max_W6_ZR_calls','max_A49_or_W6_rank2_calls','rank2_LA_log_bound','rank2_Lx_log_bound','note'],sorted(famrows,key=lambda r:(r[0],r[1])))
    return len(rows),len(outerrows),len(layerrows),oldvals

def extract(path,names,env):
    tree=ast.parse(path.read_text(encoding='utf-8'),filename=str(path));nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names]
    assert {n.name for n in nodes}==set(names)
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(path),'exec'),env)
    return env

def replay():
    # Exact wrapper definitions extracted without importing unavailable full trees.
    # CL is a minimal test adapter (real selector + frozen _cert); no claim loader gate replay.
    sys.path.insert(0,str(IN/'a49'))
    import selector
    ce=extract(IN/'loader/cl7load.py',['_cert'],{'Fraction':F,'CL7Gap':ValueError})
    trace=[]
    class CL:
        def a49_select(self,u):
            s=selector.select(tuple(u));assert type(s) is selector.Selection;ce['_cert']([abs(x) for x in u],s.time,6);trace.append((tuple(u),s.branch,s.time));return s
    env=extract(IN/'src/cl7/cl7bind.py',['nrm','a49_w6','w6_time'],{'F':F,'math':math,'CNT':Counter(),'REC':[],'MAXIN':defaultdict(int),'A49Domain':ValueError,'CL':CL()})
    ge=extract(IN/'src/cl7/g2cl7.py',['nrm','w6'],{'F':F,'gcd':math.gcd,'floor':math.floor,'CLB':types.SimpleNamespace(a49_w6=env['a49_w6'])})
    # One small reference per exit, plus a scale stress case, dedup/padding, and two known geometric baselines.
    picks={}
    for r in read('reference_cp04/replay.tsv'):
        v=tuple(map(int,r['speeds'].split(',')));br=r['branch'];k=(int(r['normalized_b']),v)
        if br in BR and (br not in picks or k<picks[br][0]):picks[br]=(k,v,F(r['time']))
    cases=[]
    for i,e in enumerate(BR):
        _,v,t=picks[e];cases.append((e+' baseline',v+(v[0],),e,t))
        g=(1<<129)+17;vals=tuple((-1 if j%2 else 1)*a*g for j,a in enumerate(v))+(v[0]*g,)
        cases.append((e+' signed scale',vals,e,t/g))
    cases += [('pad one',(3,)*6,'finite',F(1,18)),('pad two',(2,-2,4,4,2,-4),'finite',None),
              ('Q161 baseline1',(111,166,238,277,336,111),'rank2',F(218909,858438)),
              ('Q161 baseline2',(69,102,104,183,254,69),'rank3',F(39148,61993))]
    out=[]
    def width(x):return max(1,abs(x).bit_length())
    def closed(v,t):
        a,D=t.numerator,t.denominator;return 0<a<D and all(6*min((a*x)%D,D-(a*x)%D)>=D for x in v)
    for name,v,expect,t0 in cases:
        for site,fn in [('w6',ge['w6']),('certify',lambda v:env['w6_time'](v,'certify'))]:
            prev=len(trace);t=fn(v);assert len(trace)==prev+1
            U,br,s=trace[-1];g=math.gcd(*v);w=max(map(width,v));b=max(map(width,U));h=max(width(s.numerator),width(s.denominator));ht=max(width(t.numerator),width(t.denominator))
            assert br==expect and (t0 is None or t==t0),(name,br,t,t0)
            assert b<=w+2 and math.gcd(*U)==1 and len(set(U))==5 and tuple(sorted(U))==U
            assert t==s/g and closed(U,s) and closed(v,t)
            tb=10 if br=='finite' else 2*b+7
            assert h<=tb and ht<=tb+w
            assert s.denominator<=(876 if br=='finite' else 24*sum(u*u for u in U))
            out.append((name,site,','.join(map(str,v)),','.join(map(str,U)),g,w,b,br,str(s),str(t),h,tb,ht,tb+w,'PASS','exact wrapper functions; CL stub=real selector+frozen _cert'))
    for name,v in [('zero',(0,1,1,2,3,4)),('gt5',(1,2,3,4,5,6))]:
        for site,fn in [('w6',ge['w6']),('certify',lambda v:env['w6_time'](v,'certify'))]:
            prev=len(trace)
            try:fn(v)
            except (AssertionError,ValueError):pass
            else:raise AssertionError('did not reject '+name)
            assert len(trace)==prev
            out.append((name,site,','.join(map(str,v)),'','','','','REJECT','','','','','','','PASS','negative domain, no selector call'))
    write('replay.tsv',['case','entry','original_vals','S2','g','w','b_normalized','branch','selector_time','restored_time','observed_t0_bits','bound_t0_bits','observed_restored_bits','bound_restored_bits','status','scope'],out)
    return len(cases)*2,4,Counter(r[7] for r in out)

def alpha_crosscheck(q):
    ref=read('reference_cp01/q162_q160_compare.tsv');out=[]
    original={(int(r['m']),int(r['R'])):int(r['U']) for r in read('reference_q162/kernel_summary.tsv') if int(r['k'])==int(r['R']) and int(r['B'])==5}
    assert 3**5<2**8 and 6**5<2**13
    for r in ref:
        m,R,a=int(r['m']),int(r['R']),int(r['alpha']);mu=1
        for _ in range(R):
            h=a*mu;mu=2*h*3**h.bit_length()*mu
        assert mu.bit_length()==int(r['common_exact_recurrence_U_bits'])
        ell=F(0);lga=F((a**64-1).bit_length(),64)
        for _ in range(R):ell=F(18,5)*ell+F(13,5)*(1+lga)
        assert ell.numerator//ell.denominator+1==int(r['common_rational_U_bits'])
        assert original[m,R]==int(r['original_q162_U_bits'])
        if r['alpha_origin']=='Q160 LH candidate':assert mu==q.mu_recurrence(a,R)[-1]
        out.append((m,5,R,a,r['alpha_origin'],mu.bit_length(),r['common_rational_U_bits'],r['original_q162_U_bits'],'PASS; B=5/LH candidate; old retained'))
    write('alpha_crosscheck.tsv',['m','B','R','alpha','origin','exact_recurrence_U_bits','common_rational_U_bits','original_Q162_U_bits','status'],out)
    return len(out)

def ledger():
    rows=[
      ('6.5-6.7','chain6_v8:481-523; Q160 bc160:258-289','Q160 rank>=3 original subtotal','reuse conditional','F5 per layer; A49 absent','Q160 LH/BC submitted; not new proof'),
      ('6.9','chain6_v8:244-251,524,540,554,541','CP04 CL6_dim1_3/4','add at most once','all seven nonplane exits mutually exclusive; use coefficient max','exclude L237-243 and plane exits'),
      ('6.9 pre','chain6_v8:237-242','E6_pre(A,w,x)','OPEN outside A49','rank2 umn.construct missing body, F5/time/threshold','need frozen umn and F5/rank2 mapping'),
      ('6.8','chain6_v8:242-243','E6_LR2','OPEN outside nonplane','exclusive from 6.9','not included'),
      ('6 entry d=3/4','chain6_v8:532-539,552','E6_entry_d','OPEN outside A49','fixed B kernel candidate in Q162; top solve etc not merged','Q160 chain has only d1/2'),
      ('Q160 entry accounting','bc160.py:275-284; Q160 sec1.4/5.3','E_kernel_top/entry','scope difference','script uses mu only to set LA; starts total=entry_solve','no independent multirow primitive cost term in baseline code; do not assume it has been paid'),
      ('7.5','g2cl7:33-48,75,96-117','W6_e(LV+1)','replace old poly45 for nonplane','once per visited rank r>=3, max 3/2/1 for dim1/2/3','conditional LV from Q160 comp_centre'),
      ('7.5 mixed','selector:106-112; bc160:222-239','old_poly45 + plane_partial + E_plane_coords','partial','old polygons/rule only once per plane alternative','L107-108 coordinates/primitive gcd not priced; plane domain conditional Q157'),
      ('7.6','threefcl7:48-52; cl7bind:72-93','W6_certify(w2)','separate once if rank2 reached','before LR2-SQ vs R7 split, dims4/5 direct','w2 mapping requires frozen umn.construct; conditional w2<=LA_final+omega+2'),
      ('7.11/7.12','threefcl7:53-57','E7_endpoint','OPEN outside A49','LR2-SQ or R7 plane readout','not priced by CP05'),
      ('load','loader:345-371; selector:39-41','C_load once + fixed decode arithmetic','separate','CP02 load_cost.tsv; no per-call repetition','runtime parameter'),
      ('runtime','cl7bind:67-69,79,87-88; chain6_v8:250,542-549','C_runtime(w,b,j)','OPEN','history/decimal logs/containers/objects/actual Fraction/isqrt','see CP04 runtime_parameters.tsv; not included in polynomial'),
    ]
    write('scope_ledger.tsv',['path','source','term','treatment','count_or_overlap','gap'],rows)
    diff=[
      ('CP04 branch_polynomials.tsv','CP05 cp04_crosscheck.tsv','same scopes / exact coefficients','37','37','all exact sums and three evaluations match'),
      ('Q160 sec5.3','bc160.py:192-215,275-289; chain6_v8:246','first scope difference for CL6','A49 nonplane OPEN; rank2 6.9 outside','A49 only at rank2; Delta6 once','not per-layer cost; baseline unchanged'),
      ('Q160 sec1.4/5.3','bc160.py:275-284','top kernel accounting','text says included','script total starts entry_solve; mu used for LA','record scope difference; leave named term, no proof judgement'),
      ('Q160 comp_a49_plane','CP05 layer_substitutions.tsv','CL7 nonplane-only layer','old poly45 charged even for nonplane','subtract exact old poly then replace W6','mixed alternate retains old poly only on plane side'),
      ('Q160 bc.out','CP05 composition_polynomials.tsv','Q160 original exact integer ceiling coefficients','P6/P7 5 each','10/10','exact reproduce; no floating logs or display'),
      ('CP04 core+loader','CP05 w6_adapters.tsv','W6 two-stage normalize','input raw w','selector sees S2 width s<=w+2 or <=8 finite','real repeat normalization; add outer and original nrm once'),
    ]
    write('first_differences.tsv',['reference','new_source','scope','previous','current','interpretation'],diff)

def main():
    n,r=verify();q=import_q160();old,costs=cp04_reconstruct();a=alpha_crosscheck(q);p,o,l,b=generate(q,old,costs);ledger();s,f,br=replay()
    summary=f'Python {sys.version.split()[0]}\ncommand: python3 -I -S -B recalc.py\ninput SHA: {n}; reference SHA: {r}; A49 five ZIP members identical\nCP04 2077 primitive cost rows, 37 polynomial sums + 111 evaluations exact\nQ160 integer rational-log checks 7; Phi expansion 50; old coefficients 10/10 exact\nQ162/Q160 alpha recurrence comparisons {a}\ncomposition polynomials {p}; outer primitive rows {o}; layer rows {l}\nW6 wrapper replays {s}; domain rejects {f}; branches {dict(sorted(br.items()))}\nAll checks PASS. Wrapper definitions extracted; loader/full chain not run. TEST/candidate. WEB OFF.\n'
    (ROOT/'replay.log').write_text(summary,encoding='utf-8');print(summary,end='')
if __name__=='__main__':main()
