"""Q166 CP04: connect seven non-plane exits; standard library, WEB OFF.
One command: python3 -I -S -B recalc.py
Prior CP03 candidate model is imported byte-for-byte; Q084 signed aggregate
iteration caps are separate and not double charged. See stage report.
"""
from pathlib import Path
import csv, hashlib, sys, zipfile, json
from fractions import Fraction as F
from math import gcd
from collections import Counter
ROOT=Path(__file__).resolve().parent
IN=ROOT/'inputs'
sys.dont_write_bytecode=True
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
sys.path.insert(0,str(ROOT/'reference_cp03'))
from heavy import P,B,mx,cl2,A,M,G,Engine,dotH,subH,gso,project,affine,bez,lll,hkz,image,comboR,comboI,width

DS=(2,6,4,12,11,10,9,8,7,5,3)
DS3=tuple(range(13,25))
BR=('finite','rank4','rank3-Z14','middle-babai','rank3','rank2','rank1','plane-middle-prefix','plane-low-prefix')
GEOM=BR[1:]

def tsv(name,head,rows):
    with (ROOT/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head);w.writerows(rows)

def read(name):
    with (ROOT/name).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))

def verify():
    out=[]
    for name,base in [('INPUT_SHA256SUMS',ROOT),('REFERENCE_SHA256SUMS',ROOT),('supplemental/q076/SHA256SUMS',ROOT/'supplemental/q076')]:
        count=0
        for line in (ROOT/name).read_text().splitlines():
            d,p=line.split(maxsplit=1);p=p.lstrip('*');assert hashlib.sha256((base/p).read_bytes()).hexdigest()==d,(name,p);count+=1
        out.append(count)
    with zipfile.ZipFile(IN/'a49/zip/PT019-Q109-A49-T01-selector-v0.1-poly45v2.zip') as z:
        for p in ('selector.py','lattice.py','poly45.py','finite.json','Q109-NOTE.txt'):
            a=[s for s in z.namelist() if s.rsplit('/',1)[-1]==p];assert len(a)==1 and z.read(a[0])==(IN/'a49'/p).read_bytes()
    with zipfile.ZipFile(ROOT/'supplemental/PT019-Q166-SUPP-Q076.zip') as z:
        for p in z.namelist():assert z.read(p)==(ROOT/'supplemental/q076'/p).read_bytes(),p
    return out

def eval_sub(p,x):
    s=P(0)
    for i,c in enumerate(p.c):s+=c*x**i
    return s

def smallints(E,site,n,h,desc):E.ints(site,n,0,P.of(h),desc)

def dual(E,h,r,site):
    # All augmented entries at one pivot-stage boundary use the same H.
    h=P.of(h);H=mx(P(1),dotH(h,h,5));E.frac(site+' -> lattice:197',r*r*11,H,'Gram: 5 mul + 5 sum + 1 F conversion for each entry; identity fixed')
    for i in range(r):
        old=H;norm=2*old+1;new=2*old+norm+2
        smallints(E,site+f' -> lattice:199-200 pivot{i+1}',r+2,old,'pivot scan and swap; zero tests')
        E.frac(site+f' -> lattice:201 pivot{i+1}',2*r,norm,'divide each augmented pivot-row component by original pivot')
        E.frac(site+f' -> lattice:202-204 pivot{i+1}',4*r*(r-1),new,'for each nonpivot row: 2r mul and 2r sub; factor taken from old row')
        H=mx(old,norm,new)
        E.note(site,'GJ pivot',r,1,old,H,0,f'normalized pivot row={norm}; raw multiplication separately widened by Engine')
    out=comboR(E,H,h,r,5,site+' -> lattice:205',r)
    E.note(site,'dual output',r,1,h,out,0,'Gram positive definite on independent rows; reverse order cost excluded from arithmetic')
    return out

def centred(E,z,c,k,site):
    z,c=P.of(z),P.of(c);rhs=dotH(z,c,5)
    E.frac(site+' -> selector:57-58',12*k,mx(z,c,rhs),'5 mul + 5 add + F conversion and denominator check per normal')
    H,p,_=affine(E,z,5,k,site+' -> selector:59',rhs=rhs)
    out=subH(c,p,P(1));E.frac(site+' -> selector:60',10,mx(c,p,out),'integer translation; c-point, 5 products and 5 differences')
    E.note(site,'centred output',k,1,z,out,p,'rhs integral asserted; translate preserves centre denominators')
    return out

def first_center(E,z,site):
    # z squared norm <=5, so all coordinates bounded by 2, use 3 bits.
    a=centred(E,z,P(3),1,site+' -> selector:73 or 75')
    E.ints(site+' -> selector:71-82',70,5,P(12),'branch and support sorting, signs, fixed small integer arithmetic; upper union of alternatives')
    E.frac(site+' -> selector:74-81',25,P(32),'fixed small centre constructors, last-coordinate update and dot assertion; charged even if centred chosen')
    return mx(a,P(3))

def margin(E,c,site):
    c=P.of(c);H=4*c+12
    E.frac(site,40,H,'five double mod1, subtract from 1, min comparisons, final minus 1/6; conservative width')
    # Translation invariant. All first_center coordinates have denominators dividing 2,5 or 3,
    # hence common denominator at most 5 before subtracting 1/6, and resulting margin <=1/3.
    return P(8)

def norm_test(E,h,m,site):
    h,m=P.of(h),P.of(m);norm=dotH(h,h,5);H=mx(norm,2*m+P(16),h)
    E.frac(site,18,H,'dot of first row, margin square, fixed fraction division and compare; nonzero margin on successful path')

def grid(E,h,k,ds,site):
    h=P.of(h);N=sum(d**k for d in ds);J=sum(d//2 for d in ds);D=len(ds)
    # Every incumbent margin from grid is nonnegative and <=1/3, denominator <=6*d<=144.
    # For each d, strict improvement increases integral min_residue by >=1, at most floor(d/2) times.
    E.ints(site+' -> selector:87-91',8*D,D+5*k*D,mx(h,32),'per-denominator floor/compare and residue preparation; reduce each original base coordinate')
    E.frac(site+' -> selector:87-90',1+4*D,P(32),'initial best, F(d//2,d), F(1,6), difference and comparison; fixed denominator')
    # per column k products and k sum operations, one mod, two min comparisons, subtract,
    # three products in threshold, one add, one compare. Extra room for loop counters and d//2.
    E.ints(site+' -> selector:92-99',5*N*(k+8)+6*N,5*N*(k+5)+2*N,P(32),'bounded co, residues, threshold operands; max 5 columns per candidate')
    out=h+10
    E.ints(site+' -> selector:100',5*k*J+3*J,5*k*J,out,'improving candidates only; exact integer combo of original base, not residue columns')
    E.frac(site+' -> selector:100-102',8*J,mx(out,32),'margin subtraction, five F(x,d), threshold and comparison')
    E.note(site,'grid candidates',k,N,h,out,P(8),f'denoms={ds}; columns={5*N}; improvements<={J}; preparation={5*k*D}')
    return out,P(8)

def nearest(E,h,t,r,site):
    h,t=P.of(h),P.of(t);orth,sizes,_=gso(E,h,r,5,site+' -> lattice:209')
    resid=t
    for j in range(r-1,-1,-1):
        d=dotH(resid,orth[j],5);q=d+sizes[j]+2;new=subH(resid,h,q)
        E.frac(site+f' -> lattice:211-212 j{j}',22,mx(resid,h,d,q,new,orth[j],sizes[j]),'10 dot slots, rational ratio, round, 10 sub slots')
        resid=new
    out=subH(t,resid,P(1));E.frac(site+' -> lattice:213',10,mx(t,resid,out),'target-residual')
    E.note(site,'nearest output',r,1,t,out,0,'reverse GSO; integer round coefficients; gamma rows rational')
    return out

def lift_projection(E,p,u,bezH,site):
    p,u,bezH=map(P.of,(p,u,bezH));d=dotH(bezH,p,5);out=subH(p,u,d)
    E.frac(site+' -> lattice:218-220',30,mx(p,u,bezH,d,out),'10 dot slots, 10 sub slots, 5 F conversions and 5 integer conversions; denominator tests separately')
    smallints(E,site+' -> lattice:219',5,out,'five denominator==1 assertions')
    E.note(site,'integral projection lift',5,1,p,out,out,'successful lift_projection asserts denominator 1; no denominator discarded without assertion')
    return out

def time_at(E,u,bezH,c,gamma,normals,r,k,site):
    u,bezH,c,gamma,normals=map(P.of,(u,bezH,c,gamma,normals));h=mx(u,normals)
    orth,_,_=gso(E,h,k+1,5,site+' -> selector:64')
    target=project(E,c,orth,5,site+' -> selector:65')
    y=nearest(E,gamma,target,r,site+' -> selector:66')
    l=lift_projection(E,y,u,bezH,site+' -> selector:67')
    residual=subH(c,l,P(1));num=dotH(residual,u,5);den=dotH(u,u,5);quot=num+den+2
    E.frac(site+' -> selector:67-68',32,mx(residual,num,den,quot+2),'subtract integral lift; two 5-term dots; two-arg F and mod1')
    t=2*u+7 # d_c<=24, ||U||^2<5*2^(2b); normalized t0 modulo 1
    E.note(site,'time_at normalized output',r,1,c,t,0,f'generic premod quotient width={quot}; denominator bound follows from integral lift and centre common denominator <=24; Q157')
    return t

def reduced_plane(E,h,site):
    h=P.of(h);_,l,*_=lll(E,h,h,2,5,site+' -> selector:116')
    dot=2*l+cl2(5)+2;D=2*dot+2
    E.ints(site+' -> selector:118',17,17,D,'three 5-term integer dots, two products, subtraction; determinant not squared again')
    E.note(site,'plane basis and determinant',2,1,h,l,D,'integer lifts give p,q; D nonnegative')
    return l,D

def geom(E,br):
    E.path=br;u=B
    rel,_,_=affine(E,u,5,1,'selector:154',homogeneous=True);bezH,_=bez(E,u,5,'selector:155')
    d,l=hkz(E,rel,rel,4,5,'selector:156')
    # Initial rows and lifts are the same integer relation basis; HKZ returns their integral combinations.
    E.ints('selector:158-163',10,5,2*mx(d,l)+4,'Z squared norm, branch comparisons; integer z from integral relations')
    if br=='rank4':
        gamma=dual(E,d,4,'selector:160');return time_at(E,u,bezH,P(2),gamma,P(1),4,0,'selector:160'),None
    z=P(3) # Z<=14 gives |z_i|<=3; use width 3; lower cases even tighter.
    if br=='rank3-Z14':
        x,l=image(E,rel,z,4,1,5,'selector:164')[:2];d,l=hkz(E,x,l,3,5,'selector:165')
        E.frac('selector:166',13,dotH(d,d,5)+4,'4 * squared norm >=37 assertion')
        c=centred(E,z,P(2),1,'selector:167');gamma=dual(E,d,3,'selector:167')
        return time_at(E,u,bezH,c,gamma,z,3,1,'selector:167'),None
    if br in ('middle-babai','plane-middle-prefix'):
        rhs=dotH(P(2),z,5)+2;E.frac('selector:168',12,rhs,'HALF dot z and round; integral rhs')
        _,shift,_=affine(E,z,5,1,'selector:168',rhs=rhs)
        c=subH(P(2),shift,P(1));E.frac('selector:169',10,c,'HALF-shift')
        x,l,_=image(E,rel,z,4,1,5,'selector:170');d,l,*_=lll(E,x,l,3,5,'selector:171')
        gamma=dual(E,d,3,'selector:172');_,sizes,H=gso(E,gamma,3,5,'selector:173')
        E.frac('selector:174',10,3*(mx(*sizes)+1)+12,'sum GS sizes, Z product, F(4Z,9), Z mod 2, compare')
        if br=='middle-babai':return time_at(E,u,bezH,c,gamma,z,3,1,'selector:175'),None
        v=lift_projection(E,gamma,u,bezH,'selector:176');p,D=reduced_plane(E,mx(u,v),'selector:177');smallints(E,'selector:178',8,D,'MIDDLE_BOUNDS lookup and compare; fixed container runtime excluded')
        E.note('selector:179','plane_time HANDOFF',2,1,p,D,0,'stop before plane_time, no scale restoration/closure charged here');return None,None
    c=first_center(E,z,'selector:123');x,l,_=image(E,rel,z,4,1,5,'selector:124');d,l=hkz(E,x,l,3,5,'selector:125')
    m=margin(E,c,'selector:126');norm_test(E,d,m,'selector:127')
    if br=='rank3':
        gamma=dual(E,d,3,'selector:128');return time_at(E,u,bezH,c,gamma,z,3,1,'selector:128'),None
    q=dotH(l,z,5)+P(5)+2;zz=subH(l,z,q)
    E.frac('selector:129-130',12,mx(q,zz),'dot lifts[0] with z, F(...,Z), round; integer update separately')
    E.ints('selector:129-130',25,10,2*zz+5,'z2 update and squared norm guard; on successful guard ||z2||^2<=37')
    z2=P(3);normals=mx(z,z2) # abs <=6, <=3 bits
    W,_,_=affine(E,normals,5,2,'selector:133',homogeneous=True);_,W,*_=lll(E,W,W,3,5,'selector:134')
    c,m=grid(E,W,3,DS,'selector:135');smallints(E,'selector:136',1,P(1),'centre exists')
    x,l,_=image(E,rel,normals,4,2,5,'selector:138');d,l=hkz(E,x,l,2,5,'selector:139');norm_test(E,d,m,'selector:140')
    if br=='rank2':
        gamma=dual(E,d,2,'selector:141');return time_at(E,u,bezH,c,gamma,normals,2,2,'selector:141'),None
    ell=l;normals=mx(normals,ell) # L142 integer lift, Q076 L parameter uses actual ell.
    W,_,_=affine(E,normals,5,3,'selector:143',homogeneous=True);p,D=reduced_plane(E,W,'selector:143')
    c,m=grid(E,p,2,DS,'selector:144');c3,m3=grid(E,p,2,DS3,'selector:146');c=mx(c,c3);m=mx(m,m3)
    norm=dotH(u,u,5);H=mx(D,2*m+norm+5)
    E.frac('selector:145-147',16,H,'c is None tests, margin squared, norm U squared, product 4m*m*norm, comparison; fallback charged worst-case')
    if br=='plane-low-prefix':
        E.note('selector:150','plane_time HANDOFF',2,1,p,D,ell,'stop before plane_time, no scale restoration/closure');return None,ell
    d,_,_=image(E,rel,normals,4,3,5,'selector:148');gamma=dual(E,d,1,'selector:149')
    return time_at(E,u,bezH,c,gamma,normals,1,3,'selector:149'),ell

def finite(E):
    E.path='finite';K=9789;Q=146
    E.ints('selector:46-48',5*Q,0,P(8),'fixed comparison linear-scan envelope; actual cache/dict runtime separate')
    E.ints('selector:48,51',7,0,P(K),'4 AND, negative, AND, bit_length: abstract full-width bit scan A(K)=K+1')
    E.ints('selector:49-52',3,0,P(K),'zero check, index subtraction and fixed lookup bookkeeping')
    E.put('selector:52','positive constructor gcd',1,P(10),'G','signed-safe CP03 model; overcharges positive gcd')
    E.ints('selector:52',4,2,P(10),'positive constructor sign and normalization; max table denominator 876')
    return P(10)

def raw_parts(E,br):
    # Use B as raw w here; b<=w+2, c<=w for all w>=1 incl padding.
    w=B;b=P(8) if br=='finite' else w+2;c=w;t=P(10) if br=='finite' else 2*b+7
    E.path=br+'/raw_normalize'
    E.put('selector:186','gcd fold',5,w,'G','five raw integer args, signed-safe; common <=raw abs max')
    E.ints('selector:184-192',100,5,w+3,'CP02 fixed-size compare/abs/fill and exact //; actual containers separate')
    E.ints('selector:193',6,5,2*b+3,'norm square and threshold')
    E.path=br+'/raw_core_close'
    E.frac('selector:194',1,mx(t,c,t+c),'scale recovery; n0 unchanged or decreases; denominator <=g*D0')
    H=mx(w+t,t+c)+3
    E.ints('selector:29-35,195',15,15,H,'five closed checks: 1 product, 1 mod, 1 factor, subtract/min/compare each')
    E.path=br+'/raw_loader';E.ints('loader:377',5,0,w,'five abs values')
    E.ints('loader:334-340,373-377',17,25,H,'two product/mod evaluations per coordinate, range comparisons')
    E.path=br+'/raw_cl6_common';E.ints('chain6_v8:251; m2_first:197-198; chain6_v8:141-145',34,50,H,'two full closed checks at certify2 return')
    E.path=br+'/raw_cl6_dim1_3';E.ints('chain6_v8:554',34,50,H,'two full closed checks at handle return')
    E.path=br+'/raw_cl6_dim4';E.ints('chain6_v8:541',17,25,H,'one full closed check after single delete')
    return t,t+c

def generate():
    E=Engine();height=[];pol=[];q084=[];q076=[];gr=[]
    exits=read('reference_cp02/exit_counts.tsv');ref={r['exit']:r for r in exits}
    # All normalized path terms use b. Raw terms use w. No cross-branch sums.
    E.path='finite';t=finite(E);height.append(('finite',str(t),'none','b<=8; fixed table'))
    for br in GEOM:
        t,ell=geom(E,br);height.append((br,str(t) if t else 'handoff',str(ell) if ell else 'not reached','b=max bit_length(normalized U)'))
        # Q084's signed aggregate caps, no reuse of candidate per-call constants as signed.
        L=ell+7 if ell else P(0)
        lam=P(-1,1) # exact b-1; coefficient arithmetic permits negative constant here only
        if ell:eg=24*lam+8*L+200
        else:eg=24*lam+200
        im=1512*lam+7956
        eg0,im0={'rank4':(79,(0,0)),'rank3-Z14':(117,(1896,504)),'middle-babai':(94,(1896,504)),'rank3':(117,(1770,504)),'rank2':(157,(4170,1008)),'rank1':(200,(7956,1512)),'plane-middle-prefix':(94,(1896,504)),'plane-low-prefix':(200,(4170,1008))}[br]
        egsite=24*lam+eg0+(8*L if ell else 0);imsite=im0[0]+im0[1]*lam
        q084.append((br,'Q084-A00 sec1; Q076-A02 L127-128','lambda=b-1',str(ell) if ell else 'L142 not reached',str(L) if ell else '0 convention; Q076 shorter prefix',str(eg),str(im),'signed aggregate Q084 only; b/ell substitution TEST; early prefix L=0 uses Q076 candidate branch table','not added to local cost; independent alternative count cap'))
        q076.append((br,str(egsite),str(imsite),'Q076 L151-160 candidate branch-specific; Q084 signs aggregate, not each individual row'))
    q084.insert(0,('finite','selector:193','lambda=b-1','not reached','not reached','0','0','static zero','no geometric calls'))
    for br in BR[:7]:
        t,D=raw_parts(E,br);base=E.totals[br]
        # for finite the base is fixed; all others b<=w+2.
        wbase=eval_sub(base,B+2)
        core=wbase+E.totals[br+'/raw_normalize']+E.totals[br+'/raw_core_close'];load=core+E.totals[br+'/raw_loader']
        common=load+E.totals[br+'/raw_cl6_common'];d13=common+E.totals[br+'/raw_cl6_dim1_3'];d4=common+E.totals[br+'/raw_cl6_dim4']
        for scope,var,p in [('normalized_branch','b',base),('core','w',core),('core+loader','w',load),('CL6_dim1_3','w',d13),('CL6_dim4','w',d4)]:
            assert len(p.c)<=5 and all(x>=0 for x in p.c)
            pol.append((br,scope,var,str(p).replace('*b','*'+var),','.join(map(str,[p[i] for i in range(5)])),p(8),p(32),p(128),'TEST/candidate abstract arithmetic; no runtime/load'))
    for br in BR[7:]:
        p=E.totals[br];pol.append((br,'prefix_to_plane_time','b',str(p),','.join(map(str,[p[i] for i in range(5)])),p(8),p(32),p(128),'TEST/candidate prefix only; no plane_time or closure'))
    tsv('a49_cost.tsv',['path','frozen_location','unit','kind','max_count','operand_bits_bound','raw_temp_bits_bound','integer_A_count','integer_M_count','gcd_count','priced_integer_bits','cost_polynomial','constant','growing','status','detail','variable'],[(*r,'w' if '/raw_' in r[0] else 'b') for r in E.rows])
    tsv('branch_bounds.tsv',['path','site','unit','rank_or_active_cols','max_count','input_bits','output_or_current_bits','lift_or_point_bits','details','status'],E.meta)
    tsv('branch_height.tsv',['exit','normalized_time_bits_or_handoff','L142_lift_width_ell','domain'],height)
    tsv('branch_polynomials.tsv',['exit','scope','variable','polynomial','coefficients_c0_to_c4','eval_8','eval_32','eval_128','status'],pol)
    tsv('q084_mapping.tsv',['exit','source','lambda','ell','L_upper','aggregate_egcd_loop_bound','aggregate_image_loop_bound','status','usage'],q084)
    tsv('q076_branch_caps.tsv',['exit','egcd_loops_bound','image_loops_bound','status'],q076)
    # Compare expanded heavy calls and grid rows to CP02 by actual Engine notes.
    for br in GEOM:
        rows=[r for r in E.meta if r[0]==br];cnt=Counter(r[2] for r in rows);sv=sum(int(r[4]) for r in rows if r[2]=='SVP visit incl root');gridN=sum(int(r[4]) for r in rows if r[2]=='grid candidates')
        data={'hkz':cnt['HKZ output'],'lll':cnt['LLL iterations']+cnt['LLL early return'],'shortest_coeff':cnt['SVP visit incl root'],'SVP visit nodes':sv,'image_basis':cnt['image_basis loops'],'centre_grid':cnt['grid candidates'],'grid candidates':gridN,'dual':cnt['dual output'],'time_at':cnt['time_at normalized output'],'nearest':cnt['nearest output'],'plane_time HANDOFF':cnt['plane_time HANDOFF']}
        for unit,v in data.items():
            ex=int(ref[br][unit]);assert v==ex,(br,unit,v,ex);gr.append((br,unit,ex,v,'MATCH'))
    tsv('count_crosscheck.tsv',['exit','unit','CP02','CP04','status'],gr)
    # Non-arithmetic parameters remain distinct, once-load file copied from CP02.
    tsv('runtime_parameters.tsv',['location','scope','parameter','first missing binding'],[
        ('selector:184-192','per select','C_norm_runtime(w)','actual set/hash/sort/type implementation; finite comparison envelope only'),
        ('selector:39-52;loader:363','once / per finite','C_pinned_load+C_json; C_cache+C_dict+C_list','CP02 load_cost.tsv; fixed bit scan abstract only'),
        ('lattice:82 or selector:52','per geometric/finite','C_fraction_actual(H)','CP03 abstract F cap not actual CPython implementation; Q160 BC/Phi submitted'),
        ('lattice:158','per SVP node','C_isqrt_actual(H)','binary-search arithmetic model, not CPython instruction bound'),
        ('selector:22-26,197; loader:373-377','per call','C_objects','selection, proxies, lists, counters and iteration overhead'),
        ('chain6_v8:143-144,250,542-549','per CL6 endpoint','C_log_counter(w,j)','history size j, optional log and decimal I/O not priced'),
        ('selector:106-112','plane handoff only','C_plane(p,q,U)','not part of nonplane; CP05 will avoid double-counting Q160 plane part'),
        ('chain6_v8:237-243','CL6 before A49','C_pre_certify2','UMN/F5/rho threshold outside A49 endpoint; CP05 scope reconciliation')])
    return E

def normalized(u):
    g=gcd(*u);values={abs(v)//g for v in u};fill=1
    while len(values)<5:values.add(fill);fill+=1
    return tuple(sorted(values)),g

def replay():
    sys.path.insert(0,str(IN/'a49'))
    import selector as sel, lattice as lat
    meta=read('reference_cp02/cp01_replay.tsv');groups={}
    for r in meta:
        groups.setdefault(r['actual_branch'],[]).append(r)
    cases={}
    for br in BR[:7]:
        pool=sorted(groups[br],key=lambda r:(width(tuple(map(int,r['input'].split(',')))),r['input']))
        for r in (pool[0],pool[len(pool)//2],pool[-1]):
            u=tuple(map(int,r['input'].split(',')));cases[u]=(br,F(r['actual_time']),'CP01 fixed reference')
    # Actual fallback witnesses, not fabricated paths. Extra scale/duplicates and negative signs.
    for line in (IN/'logs/q161/l146/witv161.out').read_text().splitlines()[:3]:
        r=json.loads(line);u=tuple(r['speeds']);cases[u]=(r['branch'],F(r['t']),'Q161 L146 witness')
    for u,t,br in [((111,166,238,277,336),'218909/858438','rank2'),((69,102,104,183,254),'39148/61993','rank3')]:
        cases[u]=(br,F(t),'Q161 baseline')
    u0=next(u for u,(br,t,o) in cases.items() if br=='rank4');t0=cases[u0][1];scale=(1<<129)+1
    u=tuple(x*scale*(-1 if i%2 else 1) for i,x in enumerate(u0));cases[u]=('rank4',t0/scale,'new sign and scale covariance')
    u=(3,3,3,3,3);U,g=normalized(u);t=sel.short_input(U)/g;cases[u]=('finite',t,'new padded duplicate case')
    for h in (32,64,128):
        u=tuple((1<<(h-1))+(int.from_bytes(hashlib.sha256(f'CP04/{h}/{i}'.encode()).digest(),'big')%(1<<(h-1))) for i in range(5))
        cases[u]=(None,None,'new deterministic stress')
    rows=[];local=[];agg=Counter();E=Engine(False)
    tracked={'dual','nearest','lift_projection','time_at','centred','first_center','centre_grid','reduced_plane'}
    for i,(u,(expect,et,origin)) in enumerate(sorted(cases.items()),1):
        U,g=normalized(u);b=width(U);w=width(u);c=g.bit_length();norm2=sum(x*x for x in U)
        active={};cnt=Counter();seq=0;ell=None;L=0;localrows=[]
        def trace(frame,event,arg):
            nonlocal seq,ell,L
            file=frame.f_code.co_filename;fn=frame.f_code.co_name;fl=frame.f_locals
            if file not in (sel.__file__,lat.__file__):return None
            if event=='call':
                if fn in ('egcd','image_basis','low_relation'):
                    return trace
                if fn not in tracked:return None
                seq+=1;cnt[fn]+=1;d={'seq':seq,'fn':fn,'site':frame.f_back.f_lineno if frame.f_back else 0,'counts':Counter()}
                if fn=='dual':d.update(h=width(fl['rows']),r=len(fl['rows']))
                elif fn=='nearest':d.update(h=width(fl['rows']),t=width(fl['target']),r=len(fl['rows']))
                elif fn=='lift_projection':d.update(h=width(fl['point']),u=width(fl['U']),z=width(fl['bez']))
                elif fn=='time_at':d.update(u=width(fl['U']),z=width(fl['bez']),h=width(fl['centre']),ga=width(fl['gamma']),no=width(fl['normals']),r=len(fl['gamma']),k=len(fl['normals']))
                elif fn=='centred':d.update(h=width(fl['c']),z=width(fl['normals']),k=len(fl['normals']))
                elif fn=='first_center':d.update(z=width(fl['z']))
                elif fn=='centre_grid':d.update(h=width(fl['base']),k=len(fl['base']),ds=tuple(fl['denominators']))
                elif fn=='reduced_plane':d.update(h=width(fl['rows']))
                active[frame]=d;return trace
            if event=='line':
                if file==lat.__file__ and fn=='egcd' and frame.f_lineno==25:cnt['egcd_iterations']+=1
                if file==lat.__file__ and fn=='image_basis' and frame.f_lineno==111:cnt['image_iterations']+=1
                if file==sel.__file__ and fn=='low_relation' and frame.f_lineno==142:
                    lift=fl['lifts'][0];ell=width(lift);L=(140*max(map(abs,lift))).bit_length()-1
                if frame in active and fn=='centre_grid' and frame.f_lineno in (93,95,100):active[frame]['counts'][frame.f_lineno]+=1
                return trace
            if event!='return' or frame not in active:return trace
            d=active.pop(frame);checks=[];obs=0;lim=0;extra='';h=P(d.get('h',1))
            if fn=='dual':
                H=dual(E,h,d['r'],'replay');obs=width(arg);lim=H(0)
            elif fn=='nearest':
                H=nearest(E,h,P(d['t']),d['r'],'replay');obs=width(arg);lim=H(0)
            elif fn=='lift_projection':
                H=lift_projection(E,h,P(d['u']),P(d['z']),'replay');obs=width(arg);lim=H(0);checks.append(all(isinstance(x,int) for x in arg))
            elif fn=='time_at':
                H=time_at(E,P(d['u']),P(d['z']),h,P(d['ga']),P(d['no']),d['r'],d['k'],'replay');obs=width(arg);lim=H(0);checks.extend((0<arg<1,arg.denominator<=24*norm2))
            elif fn=='centred':
                H=centred(E,P(d['z']),h,d['k'],'replay');obs=width(arg);lim=H(0)
            elif fn=='first_center':
                H=first_center(E,P(d['z']),'replay');obs=width(arg);lim=H(0)
            elif fn=='centre_grid':
                H,J=grid(E,h,d['k'],d['ds'],'replay');m,cv=arg;obs=width(cv) if cv is not None else 0;lim=H(0);n=sum(x**d['k'] for x in d['ds']);j=sum(x//2 for x in d['ds']);v=d['counts'];checks.extend((v[93]<=n,v[95]<=5*n,v[100]<=j,width(m)<=J(0)));extra=f'grid:{v[93]}/{n},columns:{v[95]}/{5*n},improvements:{v[100]}/{j}'
            elif fn=='reduced_plane':
                H,D=reduced_plane(E,h,'replay');p,q,det=arg;obs=width((p,q));lim=H(0);checks.append(width(det)<=D(0));extra=f'D bits {width(det)}/{D(0)}'
            checks.append(obs<=lim);assert all(checks),(u,fn,d,obs,lim,extra,checks)
            localrows.append((i,d['seq'],fn,d['site'],d.get('h',''),obs,lim,extra,'PASS'))
            return trace
        sys.settrace(trace)
        try:s=sel.select(u)
        finally:sys.settrace(None)
        n,d=s.time.numerator,s.time.denominator;t=s.time*g
        assert 0<n<d and all(6*min(v*n%d,d-v*n%d)>=d for v in u),u
        assert expect is None or (s.branch,s.time)==(expect,et),(u,expect,et,s)
        assert b<=w+2 and c<=w
        assert t.denominator<=(876 if s.branch=='finite' else 24*norm2)
        # Signed aggregate count mapping; early paths have no L142, use 0 convention plus shorter Q076 table.
        lam=b-1;egcap=24*lam+8*L+200;imcap=1512*lam+7956
        assert ell is None or L<=ell+7
        assert cnt['egcd_iterations']<=egcap and cnt['image_iterations']<=imcap,(u,cnt,egcap,imcap)
        assert not active
        rows.append((i,','.join(map(str,u)),w,b,c,s.branch,str(s.time),expect or '',str(et) if et is not None else '',lam,ell if ell is not None else '',L if ell is not None else '',cnt['egcd_iterations'],egcap,cnt['image_iterations'],imcap,len(localrows),origin,'PASS'))
        local.extend(sorted(localrows,key=lambda r:r[1]));agg.update(cnt)
    tsv('replay.tsv',['case','speeds','raw_w','normalized_b','common_c','branch','time','expected_branch','expected_time','lambda','ell_actual','L_actual','egcd_iters','egcd_cap','image_iters','image_cap','local_checks','origin','status'],rows)
    tsv('local_replay.tsv',['case','call_id','function','caller_line','input_bits','observed_output_bits','candidate_limit','details','status'],local)
    text='command: python3 -I -S -B recalc.py\nPython: '+sys.version.split()[0]+'\n'+f'direct selector cases: {len(rows)}\nbranches: {dict(sorted(Counter(x[5] for x in rows).items()))}\nlocal checks: {len(local)}; {dict(sorted(agg.items()))}\nfailures: 0\nPlane handoffs static only. No full loader or CL6/CL7 execution. Arithmetic model conditional.\n'
    (ROOT/'replay.log').write_text(text)
    return len(rows),len(local)

def differences():
    tsv('first_differences.tsv',['reference','new','domain','old_value','new_value','interpretation'],[
       ('CP03 report sec3.3; first_differences.tsv','Q076-A02 L127-128, Q084-A00 sec1','normalized U / L142 lift','definition source missing','lambda=b-1; L<=ell+7','Q076 supplement verified; close missing-definition item. Signed aggregate only; local independent recurrences retained.'),
       ('CP02 finite_polynomials.tsv; CL6_dim1_3','CP04 branch_polynomials.tsv; finite CL6_dim1_3','w raw, finite b<=8','42*w^3+1492*w^2+20947*w+233294','74*w^3+2548*w^2+33413*w+259095','Different cost normalization: CP03 wider F slot and signed G vs submitted Q160 Phi; conservative raw normalization. Both retained; no claim of contradiction.'),
       ('CP02 exit_counts.tsv','CP04 count_crosscheck.tsv','8 geometric exits incl plane prefixes, 11 units each','88 entries','88 matches','same count units; plane_time excluded at handoff; LLL rank1 return included'),
       ('Q160 sec5.3','CP04 branch_polynomials.tsv','A49 nonplane per endpoint','OPEN (not included in P6)','7 candidate endpoint arithmetic costs','not a final P6; CP05 must perform scope substitution and multiplicity')])

if __name__=='__main__':
    n=verify();e=generate();differences();assert verify()==n
    print('hash checks',n,'cost rows',len(e.rows),'bounds rows',len(e.meta))
    if '--no-replay' not in sys.argv:
        replay();print((ROOT/'replay.log').read_text(),end='')
    assert verify()==n
