"""CP02: independent call graph and finite arithmetic audit. Stdlib, offline.
Run: python3 -I -S -B recalc.py. Only reads frozen inputs and CP01 reference.
"""
from pathlib import Path
from collections import Counter
from fractions import Fraction as F
from math import gcd
import csv, hashlib, json, sys, zipfile
ROOT=Path(__file__).resolve().parent
IN=ROOT/'inputs'
REF=ROOT/'reference_cp01'

def readrows(name):
    with name.open(encoding='utf-8',newline='') as f: return list(csv.DictReader(f,delimiter='\t'))
def tsv(name,head,rows):
    with (ROOT/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow(head);w.writerows(rows)
def verify():
    n=0
    for file in ('INPUT_SHA256SUMS','SUPPLEMENTAL_SHA256SUMS','REFERENCE_SHA256SUMS'):
        for line in (ROOT/file).read_text().splitlines():
            want,name=line.split(maxsplit=1);name=name.lstrip('*')
            assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==want,name
            if file=='INPUT_SHA256SUMS':n+=1
    with zipfile.ZipFile(next((IN/'a49/zip').glob('*.zip'))) as z:
        for name in ('selector.py','lattice.py','poly45.py','finite.json','Q109-NOTE.txt'):
            m=[p for p in z.namelist() if p.rsplit('/',1)[-1]==name]
            assert len(m)==1 and z.read(m[0])==(IN/'a49'/name).read_bytes(),name
    pin=hashlib.sha256((ROOT/'supplemental/q162/m2_first.py').read_bytes()).hexdigest()
    assert pin=='ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39'
    assert pin in (IN/'src/cl6/chain6_v8.py').read_text()
    return n

DS=(2,6,4,12,11,10,9,8,7,5,3)
GRID=(('L135',3,DS),('L144',2,DS),('L146',2,tuple(range(13,25))))
BRANCHES=('finite','rank4','rank3-Z14','middle-babai','rank3','rank2','rank1','plane-middle-prefix','plane-low-prefix')
SVP={2:12,3:65,4:396}

def grids():
    detail=[];summary=[]
    for site,k,ds in GRID:
        for d in ds:detail.append((site,k,d,d**k,5*d**k,5*k,d//2,1))
        N=sum(d**k for d in ds)
        summary.append((site,k,','.join(map(str,ds)),N,5*N,5*k*len(ds),sum(d//2 for d in ds)))
    tsv('grid_counts.tsv',['site','k','denominators','points','column_visits','prep_mods','max_improvements'],summary)
    tsv('grid_by_denominator.tsv',['site','k','d','points','column_visits','prep_mods','max_improvements','skip_test'],detail)
    assert [x[3] for x in summary]==[6083,649,4250]
    assert (ROOT/'grid_counts.tsv').read_bytes()==(REF/'grid_counts.tsv').read_bytes()
    return {site:(N,visits) for site,_,_,N,visits,_,_ in summary}

# The static expansion counts entry calls, not loop iterations. LLL/GSO loop
# rows remain local parameters I_j. Q070 SVP nodes get +1 for root convention.
def graph(grid):
    rows=[];totals={};ranks={};params=[]
    for br in BRANCHES:
        total=Counter();rr=Counter();serial=[0]
        def emit(loc,fn,r=0,n=1,note=''):
            rows.append((br,loc,fn,r,n,note,'TEST/static candidate'))
            total[fn]+=n;rr[(fn,r)]+=n
        def bez(loc,k):
            emit(loc,'bezout',k);emit('lattice:36','egcd',k,k,'one per coordinate, including zero')
        def affine(loc,n,R,ker=False):
            if ker:emit(loc,'kernel',n,1,f'{R} independent rows')
            emit(loc,'affine_integer',n,1,f'{R} independent rows')
            for j in range(R):
                k=n-j;bez('lattice:48',k)
                emit('lattice:64','egcd',k,k-1,'only nonzero weights, upper bound')
        def lll(loc,r):
            emit(loc,'lll',r)
            if r<2:return
            serial[0]+=1;tag=f'I{serial[0]}'
            params.extend([(br,loc,r,tag,'LLL iterations',tag,'lattice:124','I=2*S+r-1; S<=log_(4/3)(integer-cleared Gram potential); height in CP03'),
                           (br,loc,r,tag,'size reductions',f'{r-1}*{tag}','lattice:125-129','nonzero subset'),
                           (br,loc,r,tag,'GSO calls',f'1+{r}*{tag}','lattice:122,129,135','initial plus <=r-1 reductions and <=1 swap per iteration')])
        def hkz(loc,r):
            emit(loc,'hkz',r);lll('lattice:170',r)
            if r==1:return
            emit('lattice:173','shortest_coeff',r);emit('lattice:147-165','SVP visit nodes',r,SVP[r]+1,'Q070 node cap + one root allowance')
            emit('lattice:142','gso_fixed',r);bez('lattice:174',r)
            affine('lattice:176',r,1,True)
            emit('lattice:176-178','completion/change basis',r,1,'one construction; not the reference operation cap of 16')
            emit('lattice:179','project',1,r-1)
            emit('lattice:182-187','alignment rows',r,r-1)
            hkz('lattice:179',r-1)
        def image(loc,k):
            emit(loc,'image_basis',4,1,f'{k} normals -> rank {4-k}')
            emit('lattice:97','gso_fixed',k);emit('lattice:98','project',k,4)
            emit('lattice:109-113','elimination pivot pairs',4,6,'up to 4*3/2; each has local Euclid loop; Q084 total signed in lambda,L')
        def centre(loc):
            emit(loc,'centred',1);affine('selector:59',5,1)
        def gridcall(site,k):
            N,V=grid[site];emit('selector:'+site[1:],'centre_grid',k)
            emit('selector:92-93','grid candidates',k,N,site);emit('selector:94-95','grid column visits',k,V,site)
        def dual(loc,r):emit(loc,'dual',r)
        def time(loc,r,k):
            emit(loc,'time_at',r,1,f'{k} normals');emit('selector:64','gso_fixed',k+1)
            emit('selector:65','project',k+1);emit('selector:66','nearest',r);emit('lattice:209','gso_fixed',r)
            emit('selector:67','lift_projection',5)
        emit('selector:182-193','select',5)
        if br=='finite':
            emit('selector:193','short_input',5);emit('selector:45','finite_table cache hit',0)
        else:
            emit('selector:193','geometric',5);affine('selector:154',5,1,True);bez('selector:155',5);hkz('selector:156',4)
            if br=='rank4':dual('selector:160',4);time('selector:160',4,0)
            elif br=='rank3-Z14':
                image('selector:164',1);hkz('selector:165',3);centre('selector:167');dual('selector:167',3);time('selector:167',3,1)
            elif br in ('middle-babai','plane-middle-prefix'):
                affine('selector:168',5,1);image('selector:170',1);lll('selector:171',3);dual('selector:172',3);emit('selector:173','gso_fixed',3)
                if br=='middle-babai':time('selector:175',3,1)
                else:
                    emit('selector:176','lift_projection',5);emit('selector:177','reduced_plane',2);lll('selector:116',2);emit('selector:179','plane_time HANDOFF',2)
            else:
                emit('selector:162','low_relation',4);emit('selector:123','first_center',5);centre('selector:73 or 75 (optional)')
                image('selector:124',1);hkz('selector:125',3)
                if br=='rank3':dual('selector:128',3);time('selector:128',3,1)
                else:
                    affine('selector:133',5,2,True);lll('selector:134',3);gridcall('L135',3)
                    image('selector:138',2);hkz('selector:139',2)
                    if br=='rank2':dual('selector:141',2);time('selector:141',2,2)
                    else:
                        affine('selector:143',5,3,True);emit('selector:143','reduced_plane',2);lll('selector:116',2)
                        gridcall('L144',2);gridcall('L146',2)
                        if br=='rank1':image('selector:148',3);dual('selector:149',1);time('selector:149',1,3)
                        else:emit('selector:150','plane_time HANDOFF',2)
        if not br.endswith('-prefix'):
            emit('selector:195,29-35','closed_integer_check',5)
            emit('loader:377,334-340','closed_integer_check',5)
            # Aggregate maximum for CL6 dim L=1..3. dim L=4 has only one final check.
            emit('chain6_v8:251; supplemental m2_first:197-198; chain6_v8:141-145','closed_integer_check',5,2,'certify2')
            emit('chain6_v8:554','closed_integer_check',5,2,'dimL=1..3; dimL=4 L541 only 1')
        totals[br]=total;ranks[br]=rr
    keys=list(readrows(REF/'exit_counts.tsv')[0].keys())[1:]
    out=[(br,*[totals[br][k] for k in keys]) for br in BRANCHES]
    tsv('exit_counts.tsv',['exit',*keys],out)
    old={r['exit']:r for r in readrows(REF/'exit_counts.tsv')}
    dif=[]
    for br,*v in out:
        for k,x in zip(keys,v):
            y=int(old[br][k]);
            if x!=y:dif.append((br,k,y,x))
    tsv('cp01_count_diff.tsv',['exit','counter','CP01','CP02'],dif)
    assert not dif,dif
    tsv('call_counts.tsv',['exit','frozen_location','callee_or_loop','rank_or_width','max_count','note','status'],rows)
    tsv('rank_counts.tsv',['exit','callee','rank','max_count'],[(br,fn,r,n) for br,ct in ranks.items() for (fn,r),n in sorted(ct.items())])
    tsv('loop_parameters.tsv',['exit','call_site','rank','local_iteration_symbol','unit','max_count','frozen_location','basis_or_gap'],params)
    tsv('wrapper_counts.tsv',['entry','location','check','width','count','note'],[
      ('CL6 dimL=1..3','selector:195;loader:377','closed','5',2,'per successful A49'),('CL6 dimL=1..3','chain6_v8:251,554','closed','5',4,'two paired checks'),
      ('CL6 dimL=4','selector:195;loader:377','closed','5',2,'per successful A49'),('CL6 dimL=4','chain6_v8:251,541','closed','5',3,'two then one'),
      ('CL7 W6','selector:195;loader:377','closed','5',2,'normalized S2'),('CL7 W6','g2cl7:45 or cl7bind:90','closed','5',1,'normalized S2'),('CL7 W6','g2cl7:47 or cl7bind:92','nrm closed','<=6',1,'original values; Fraction, not integer _cert')])
    # Check historical trace counts WITHOUT claiming a fresh full replay.
    hist=readrows(REF/'replay.tsv'); hits=Counter();n146=0
    for row in hist:
        br=row['actual_branch'];c=json.loads(row['trace_counts']);hits[br]+=1;n146+=c.get('line146',0)
        assert row['closed']==row['match']=='1'
        for fn in ('hkz','lll','shortest_coeff'):
            for r in range(1,5):assert c.get(f'{fn}[{r}]',0)<=ranks[br][fn,r],(br,fn,r)
        for fn in ('kernel','affine_integer','bezout','egcd','image_basis','centre_grid','dual','time_at','nearest','lift_projection','project'):
            assert c.get(fn,0)<=totals[br][fn],(br,fn)
        for r in (2,3,4):assert c.get(f'visit[{r}]',0)<=(SVP[r]+1)*c.get(f'shortest_coeff[{r}]',0)
        for site,(N,V) in grid.items():
            l=site[1:];assert c.get(f'grid93@{l}',0)<=N*c.get(f'line{l}',0);assert c.get(f'grid95@{l}',0)<=V*c.get(f'line{l}',0)
    return len(rows),len(params),len(hist),n146,dict(sorted(hits.items()))

# Exact bit length, never floating logs. Each mask bit independently checked.
def finite_data():
    raw=(IN/'a49/finite.json').read_bytes();data=json.loads(raw);times=data['times'];masks={int(k):int(v,16) for k,v in data['masks'].items()};K=len(times)
    assert K==9789 and set(masks)==set(range(1,147));assert all(0<a<d<=876 for a,d in times)
    assert max(F(a,d).denominator for a,d in times)==876
    details=[]
    for v,bits in sorted(masks.items()):
        calc=0
        for i,(a,d) in enumerate(times):
            r=v*a%d
            if 6*min(r,d-r)>=d:calc|=1<<i
        assert calc==bits,(v,(calc^bits).bit_count());details.append((v,bits.bit_length(),bits.bit_count(),K,'0'))
    tsv('finite_mask_audit.tsv',['v','mask_bit_length','ones','checked_bits','mismatches'],details)
    meta={'bytes':len(raw),'times':K,'masks':len(masks),'mask_bits':max(x.bit_length() for x in masks.values()),'min_mask_bits':min(x.bit_length() for x in masks.values()),'hex_digits':sum(len(x) for x in data['masks'].values()),'max_hex_digits':max(len(x) for x in data['masks'].values()),'max_raw':max(max(x) for x in times),'max_denominator':max(F(a,d).denominator for a,d in times),'checked_bits':K*len(masks),'ones':sum(x.bit_count() for x in masks.values())}
    assert meta['mask_bits']==K
    (ROOT/'finite_meta.json').write_text(json.dumps(meta,sort_keys=True,indent=2)+'\n')
    return meta,times,masks

# Arithmetic accounting, not a bound on interpreter/library execution time.
def A(h):return h+1
def M(h):return (h+1)**2
def G(h):return (2*h+1)*M(h)
def GS(h):return (2*h+3)*M(h)
def PHI(h):return 32*h**3+112*h**2+132*h+52
FN={'A':A,'M':M,'G':G,'G_signed':GS,'F_Q160':PHI,'BIT':A}

def costs(meta):
    K=meta['mask_bits'];Q=meta['masks'];rows=[]
    # b=max bitlen(U), c=bitlen(common), s=b+c >= bitlen(raw speed).
    # Every width formula is an affine function of b,c; 2b+3 covers sum of 5 squares.
    def put(group,loc,unit,n,coef,kind,raw,why):
        a,b,c=coef;expr=f'{a}+{b}*b+{c}*c';rows.append((group,loc,unit,n,expr,raw,kind,f'{n}*{kind}({expr})','fixed' if not b and not c else 'growing','TEST/candidate',why,coef))
    put('core','selector:186','gcd folds',5,(0,1,1),'G_signed','s+1','signed Euclid <=2s+3 divisions, all magnitudes <=s; s=b+c')
    put('core','selector:184-192','validation/abs/dedup/pad/sort',100,(3,1,1),'A','s+4','comparison envelope: <=5 initial inputs, <=5 fill trials; fixed-size set/list model, runtime separate')
    put('core','selector:187','divide by common',5,(0,1,1),'M','s+1','exact quotient after abs')
    put('core','selector:193;lattice:7','sum of squares products',5,(3,2,0),'M','2b+3','U entries <2^b; sum <5*2^(2b)')
    put('core','selector:193;lattice:7','sum of squares adds + compare',6,(3,2,0),'A','2b+4','5 adds including sum start, 1 threshold compare')
    put('core','selector:46-48','fixed-key comparison envelope',5*Q,(8,0,0),'A','9','linear scan equivalent only; actual dict/cache runtime parameter')
    put('core','selector:48','mask AND',4,(K,0,0),'BIT',str(K+1),'five masks, four intersections')
    put('core','selector:51','negative mask, AND, bit_length',3,(K,0,0),'BIT',str(K+1),'signed width K+1; bit_length charged scan')
    put('core','selector:49-52','zero and index tests/subtract',3,(K,0,0),'A',str(K+1),'zero check plus i=bit_length-1; deliberately overcharges index')
    put('core','selector:52','Fraction positive constructor gcd',1,(10,0,0),'G','10','raw n,d<=876<1024')
    put('core','selector:52','constructor integer divisions',2,(10,0,0),'M','10','divide by gcd; model positive constructor')
    put('core','selector:52','constructor sign/zero comparisons',4,(10,0,0),'A','11','model bookkeeping; object allocations excluded')
    put('core','selector:194','Fraction division by g',1,(10,0,1),'F_Q160','2*(c+10)+1','Q160 Phi candidate; result numerator<=876, D<=876g (Q157 bound)')
    # safe: 1 product, 1 remainder, 1 factor multiply, 1 subtract, min comparison, final comparison.
    put('core','selector:29-35,195','safe multiply/mod',15,(13,1,1),'M','s+13','a*v <=s+10 bits; D<=c+10; 6*residue<=c+13')
    put('core','selector:29-35,195','safe subtract/compare',15,(13,1,1),'A','s+14','five coordinates, 3 per coordinate')
    put('loader','loader:377','abs speeds',5,(0,1,1),'A','s+1','5 abs operations')
    def cert(group,loc,n):
        put(group,loc,'repeat product/mod + factor multiply',25*n,(13,1,1),'M','s+13','5 coordinates * (2 products + 2 remainders + 1 factor)')
        put(group,loc,'subtract + min + compare + range',17*n,(13,1,1),'A','s+14','5*3 + 2 range comparisons per check')
    cert('loader','loader:334-340,373-377',1)
    cert('CL6_common','chain6_v8:251; m2_first:197-198; chain6_v8:141-145',2)
    cert('CL6_dim1_3','chain6_v8:554',2)
    cert('CL6_dim4','chain6_v8:541',1)
    tsv('a49_cost.tsv',['group','frozen_location','unit','max_count','operand_bits_bound','raw_temp_bits_bound','primitive','cost_formula','constant_or_growing','status','note'],[r[:-1] for r in rows])
    groups={'core':{'core'},'core+loader':{'core','loader'},'CL6_dim1_3':{'core','loader','CL6_common','CL6_dim1_3'},'CL6_dim4':{'core','loader','CL6_common','CL6_dim4'}}
    def evaluate(gs,b,c):return sum(r[3]*FN[r[6]](r[-1][0]+r[-1][1]*b+r[-1][2]*c) for r in rows if r[0] in gs)
    # Substitute b=8, c<=w=raw speed bit length. Coefficients via exact finite differences.
    pol=[];evals=[]
    for name,gs in groups.items():
        y0,y1,y2,y3=(evaluate(gs,8,w) for w in range(4));d3=F(y3-3*y2+3*y1-y0,6);d2=F(y2-2*y1+y0,2)-3*d3;d1=y1-y0-d2-d3
        coeff=[F(y0),d1,d2,d3];assert all(x.denominator==1 and x>=0 for x in coeff)
        for w in (4,8,16,32,64,128,1024):
            v=evaluate(gs,8,w);assert v==sum(x*w**i for i,x in enumerate(coeff));evals.append((name,w,v))
        pol.append((name,*[int(x) for x in coeff],'b=8,c<=w; excludes runtime/load; conditional Q160 Phi'))
    tsv('finite_polynomials.tsv',['scope','c0','c1','c2','c3','substitution'],pol)
    tsv('finite_eval.tsv',['scope','raw_w','cost'],evals)
    H=meta['hex_digits'];L=meta['bytes'];N=meta['times'];rawbytes=sum((IN/'a49'/x).stat().st_size for x in ('selector.py','lattice.py','poly45.py','finite.json','Q109-NOTE.txt'));zbytes=next((IN/'a49/zip').glob('*.zip')).stat().st_size
    tsv('load_cost.tsv',['location','phase','object','count','width','cost_or_parameter','status'],[
      ('selector:39-41;loader:363','once','UTF8 read + JSON tokenization',L,'8',f'{L}*C_parse_byte+C_alloc_fixed','implementation parameter'),
      ('selector:41','once','hexadecimal Horner shifts+OR',2*H,K+1,str(2*H*(K+2)),'candidate abstract model'),
      ('selector:41','once','decimal keys (<=3 digits)',Q*3,10,str(Q*3*(M(10)+A(10))),'candidate abstract model'),
      ('selector:39-41','once','decimal time pair digits (<=3 digits)',2*N*3,10,str(2*N*3*(M(10)+A(10))),'candidate abstract model'),
      ('selector:41','once','mask payload',Q,K,str(Q*K)+' bits','TEST; not object overhead'),
      ('loader:94-110,113-331,363','once','A49 package read/verify/AST',f'{rawbytes} member bytes; {zbytes} zip bytes','fixed','C_pinned_load(rawbytes,zbytes,AST)','implementation parameter; other packages excluded'),
      ('selector:45-52','per finite','cache + 5 mask reads + 1 time record',7,'fixed','C_cache+C_5dict+C_list','actual implementation parameter; comparison envelope separate'),
      ('selector:48,51','per finite','4 AND+neg+AND+bit_length',7,K,str(7*(K+1)),'candidate abstract model; in a49_cost.tsv, do not add twice')])
    tsv('runtime_parameters.tsv',['location','scope','parameter','needed_binding'],[
      ('selector:184-192','per select','C_normalize_runtime(b,c)','actual tuple/set/hash/sort/type/iteration implementation; arithmetic comparison envelope already charged'),
      ('selector:45-52','per finite','C_cache+C_5dict+C_list','pinned lru_cache/dict/list implementation; no expected-O(1) claim'),
      ('selector:52,194','per finite','C_fraction_bind(c+10)','Q160 Phi remains submitted; bind actual Fraction constructor/division or substitute independently verified primitive cap'),
      ('selector:22-26,193-197; loader:373-377','per select','C_objects','Selection allocations, type checks, iteration and proxy overhead'),
      ('chain6_v8:143-144,250,542-549','per CL6 endpoint','C_log_counter(w,j)','counter size j from run history, list/string conversion and optional file I/O; not included in arithmetic polynomial'),
      ('selector:39-41;loader:94-110,113-331,363','once','C_parse+C_pinned_load','actual parser, crypto, zip, AST, memory costs; A49 only'),
      ('lattice:22-29,110-113','geometric only','lambda,L mapping or local width recurrence','Q084 signed counts refer to Q076 definitions not present; CP03 derives local bounds; not a finite dependency')])
    return pol

def replay(times,masks):
    sys.path.insert(0,str(IN/'a49'));import selector as sel
    sel.finite_table();expected={}
    for row in readrows(REF/'replay.tsv'):
        if row['actual_branch']=='finite':
            u=tuple(map(int,row['input'].split(',')));expected[u]=(F(row['expected_time']),'CP01 frozen-log or directed reference')
    # More scale and signed/duplicate/padding tests. Independent expected time below.
    directed=[(1,2,3,4,146),(7,7,7,7,7),(1,-1,2,-2,3),(1,2,3,4,5),tuple(x*(2**256+1) for x in (1,-1,2,-2,3)),tuple(x*(2**128+3) for x in (1,2,3,4,146))]
    for u in directed:expected.setdefault(u,(None,'CP02 directed independent baseline'))
    out=[]
    for u,(t0,source) in sorted(expected.items()):
        g=gcd(*u);U=set(abs(x)//g for x in u);i=1
        while len(U)<5:U.add(i);i+=1
        U=tuple(sorted(U));assert sum(x*x for x in U)<21609
        # Independent linear scan of time table; no reliance on selector.short_input.
        i=next(i for i,(a,d) in enumerate(times) if all(6*min(x*a%d,d-x*a%d)>=d for x in U))
        a,d=times[i];t=F(a,d*g);bits=(1<<len(times))-1
        for x in U:bits &= masks[x]
        assert (bits&-bits).bit_length()-1==i
        s=sel.select(u);a,d=s.time.numerator,s.time.denominator
        closed=0<a<d and all(6*min(v*a%d,d-v*a%d)>=d for v in u)
        assert s.branch=='finite' and t==s.time and (t0 is None or t0==s.time) and closed and d<=876*g
        out.append((','.join(map(str,u)),','.join(map(str,U)),max(abs(v).bit_length() for v in u),max(v.bit_length() for v in U),g.bit_length(),i,str(t),str(s.time),int(closed),source))
    tsv('replay.tsv',['input','normalized_U','raw_w','b','c','first_index','independent_time','selector_time','closed','source'],out)
    base=[]
    for line in (IN/'logs/q161/run/chain6.a49.tsv').read_text().splitlines()[:2]:
        u,a,d,branch=line.split('\t');x=tuple(map(int,u.split(',')));s=sel.select(x);t=F(int(a),int(d));assert (s.branch,s.time)==(branch,t)
        base.append((u,branch,str(t),s.branch,str(s.time)))
    tsv('baseline_geometry.tsv',['input','expected_branch','expected_time','actual_branch','actual_time'],base)
    return len(out),len(base)

if __name__=='__main__':
    n=verify();g=grids();ng,np,nh,n146,br=graph(g);meta,times,masks=finite_data();pol=costs(meta);nr,nb=replay(times,masks);assert verify()==n
    log=f'command: python3 -I -S -B recalc.py\nPython: {sys.version.split()[0]}\ninput hashes verified: {n}; 5 zip members matched; supplemental + CP01 reference hashes verified\nstatic call rows: {ng}; local parameter rows: {np}\nCP01 trace reference checked: {nh}; L146: {n146}; branches: {br}; not rerun in CP02\nfinite mask bits checked: {meta["checked_bits"]}; mismatches: 0; ones: {meta["ones"]}\nfresh finite replays: {nr}; fresh Q161 geometry baselines: {nb}; mismatches: 0\nfull loader/chain not run; missing dependencies. Arithmetic and runtime parameters kept separate.\n'
    (ROOT/'replay.log').write_text(log);print(log,end='')
