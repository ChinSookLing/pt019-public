#!/usr/bin/env python3
"""Q199 S2D; offline stdlib, source audit and local tests, TEST only."""
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO,StringIO
from collections import Counter,defaultdict
from fractions import Fraction as F
from types import SimpleNamespace
from math import comb,gcd,floor,ceil,factorial
import ast,csv,hashlib,itertools,math,sys,re,json,dis,inspect,tempfile
ROOT=Path(__file__).resolve().parent; IN=ROOT/'inputs'; OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'result'; OUT.mkdir(parents=True,exist_ok=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
def rows(b):return list(csv.DictReader(StringIO(b.decode()),delimiter='\t'))
def tab(name,head,data):
 with (OUT/(name+'.tsv')).open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head.split('|'));w.writerows(data)
verified=[]
def reader(data,prefix,label,manifest=True):
 z=ZipFile(BytesIO(data));assert z.testzip() is None
 def rd(p):return z.read(prefix+p.removeprefix('./'))
 if manifest:
  for line in rd('SHA256SUMS').decode().splitlines():
   h,p=line.split(maxsplit=1);p=p.removeprefix('*').removeprefix('./');assert sha(rd(p))==h,(label,p);verified.append((label,p,h,'MATCH'))
 return rd
def pin(name,expected,prefix):
 data=(IN/name).read_bytes();assert sha(data)==expected;verified.append(('outer archive',name,expected,'MATCH'));return reader(data,prefix,name)
rc=pin('PT019-Q199-GPT-C-S2C.zip','baaf10e0a158c299b848b6d0d777858847e8511c3e55638777e9af97c5eae135','PT019-Q199-GPT-C-S2C/')
rb=reader(rc('inputs/PT019-Q199-GPT-C-S2B.zip'),'PT019-Q199-GPT-C-S2B/','S2B')
ra=reader(rb('inputs/PT019-Q199-GPT-C-S2A.zip'),'PT019-Q199-GPT-C-S2A/','S2A')
r1=reader(ra('inputs/PT019-Q199-GPT-C-S1.zip'),'PT019-Q199-GPT-C-S1/','S1')
q=reader(r1('inputs/PT019-Q199-PACK.zip'),'','Q199 pack',False)
c2=reader(rc('inputs/PT019-Q190-A06-CP2.zip'),'','Q190 CP2')
assert sha(rc('inputs/PT019-Q190-A06-CP2.zip'))=='c284c6e8337912f0d3a3b0ca8a84160d36a1d0853364cdf5af5f940527a3818a'
q166=pin('PT019-Q166-GPT-C-CP06.zip','d328a31e69620892a96dec560e6b925198875d17cbd751efe3524d25b61afa1c','PT019-Q166-GPT-C-CP06/')
q173=pin('PT019-Q173-GPT-C.zip','ca58343163c3c83b54c37fcbfa0bfdccf06c3c5d4e396812bef52d50a5461d17','PT019-Q173-GPT-C-CP04/')
receipt=(IN/'PT019-Q206-A10.md').read_bytes();assert sha(receipt)=='1b45b545a273bed9a86c44932a39b8ee581f8e6cc74373d6ebc544a0257de0ba';verified.append(('received text, no origin manifest','PT019-Q206-A10.md',sha(receipt),'MATCH receipt only'))
allgap={int(x['ordinal']):x for x in rows(q('q194/gap_classification.tsv'))}; aa={i:x for i,x in allgap.items() if x['category']=='a'};assert len(aa)==268
prior={}
for name,rd,p in [('S2A',ra,'audit_40'),('S2B',rb,'audit_55'),('S2C',rc,'audit_96')]:
 for z in rows(rd('result/'+p+'.tsv')):
  i=int(z['ordinal']);assert i not in prior;prior[i]=(name,z)
rem={int(x['ordinal']) for x in rows(rc('result/remaining_A77.tsv'))};sel={i:aa[i] for i in rem};assert len(prior)==191 and len(sel)==77 and set(aa)==set(prior)|rem and not set(prior)&rem
qset={i for i,x in aa.items() if x['file_line'].startswith('g2cl7.py:')};assert len(qset)==101 and qset-rem==set(range(226,230))|{231,232,234,235,237,238}|set(range(241,255))
sites={x['site_id']:x for x in rows(c2('input/g6_sites.tsv'))};obs=Counter();groups=defaultdict(Counter)
for z in rows(c2('result/g6_counts.tsv')):obs[z['site_id']]+=int(z['executions']);groups[z['site_id']][z['category']]+=int(z['executions'])
source=c2('input/src/cl7chain_v4/g2cl7.py');assert source==r1('inputs/src/g2cl7.py');sh=sha(source)
for n in ['g7.py','chain6.py','m2_first.py','zrd4.py','g1.py']:
 b=c2('input/frozen/'+n); assert b==q('frozen_q058/'+n);verified.append(('cross-pack frozen source',n,sha(b),'MATCH'))
for n in ['g2cl7.py','d4cl7.py','dispatch7.py','dom7.py']:
 assert c2('input/src/cl7chain_v4/'+n)==r1('inputs/src/'+n)
for n in ['route_components.tsv','height_substitutions.tsv','recalc.py']:
 other='q173_recalc.py' if n=='recalc.py' else 'PT019-Q173-GPT-C/'+n
 assert q173(n)==r1('inputs/ref/'+other)
assert q166('inputs/src/q160/bc160.py')==r1('inputs/ref/bc160.py')
# Parse actual row text and independent summary set. Summary is NOT a substitute for absent row evidence.
draft={}
for line in receipt.decode().splitlines():
 if re.match(r'^\d+\uff5c',line):
  p=line.split('\uff5c');i=int(p[0]);assert i not in draft and len(p)==7,(i,len(p));draft[i]=p[1:]
classes={}
for line in receipt.decode().splitlines():
 if re.match(r'^(OLD_SLOT_CONDITIONAL|EDGE_CONDITIONAL|RESERVE_CONDITIONAL|DIAGNOSTIC_RESIDUAL|LITERAL_MODEL_RESIDUAL|NEW)\uff5c\d+\uff5c',line):
  cl,n,ids=line.split('\uff5c');local=set()
  for x in ids.strip().split(','):
   a=x.strip().split('（')[0].split('\u2013');local.update(range(int(a[0]),int(a[-1])+1))
  assert len(local)==int(n),(cl,len(local),n)
  for i in local:assert i not in classes;classes[i]=cl
assert set(classes)==qset and len(draft)==72 and set(draft)<=qset
missing=qset-set(draft);assert len(missing)==29 and missing<=rem
for i,d in draft.items(): assert classes[i]==d[1]
recon=[]
for i in sorted(qset):
 z=aa[i];s=sites[z['site_id']];assert z['version_sha256']==s['version_sha256']==sh;assert z['source_expr']==s['source_expr'];m=re.search(r':(\d+):(\d+)-(\d+):(\d+):\d+$',z['site_id']);l,c,ll,cc=map(int,m.groups());assert l==ll and source.decode().splitlines()[l-1][c:cc]==z['source_expr'];assert obs[z['site_id']]==int(z['observed_executions']);recon.append((i,z['site_id'],z['file_line'],obs[z['site_id']],classes[i],'DETAIL' if i in draft else 'SUMMARY_ONLY',prior[i][0] if i in prior else 'S2D', 'MATCH'))
tab('q206_set_reconciliation','ordinal|site_id|file_line|observed|qwen_summary_class|received_detail|audit_owner|status',recon)
tab('missing_qwen_detail','ordinal|file_line|source_expr|qwen_summary_class|provenance',[(i,aa[i]['file_line'],aa[i]['source_expr'],classes[i],'GPT-C source audit; no Qwen detailed row received') for i in sorted(missing)])
# Exact inherited arithmetic; execute frozen definitions only, no CLI or float/log calls.
ns={'__name__':'q160_frozen'};bc=q166('inputs/src/q160/bc160.py');exec(compile(bc,'bc160.py','exec'),ns);P=ns['P'];B=ns['B'];C=P.k;M=ns['M'];A=ns['ADD'];G=ns['G'];lg=ns['lg'];Phi=lambda h:32*h**3+116*h*h+148*h+64 if not isinstance(h,P) else 32*h*h*h+116*h*h+148*h+64;ns['PHI']=Phi
asp=lambda h:h if isinstance(h,P) else C(h)
def cf(h):h=asp(h);assert h.deg()<=4;return h.c+[F(0)]*(5-len(h.c))
def ser(h):return ','.join(map(str,cf(h)))
def parse(s):return P([F(x) for x in s.split(',')])
def ge(h):return all(x>=0 for x in cf(h))
def mx(*args):
 p=asp(args[0])
 for x in args[1:]:p=p.maxp(asp(x))
 return p
def extract(data,names,env):
 tr=ast.parse(data);nodes=[n for n in tr.body if isinstance(n,ast.FunctionDef) and n.name in names];assert {n.name for n in nodes}==set(names);exec(compile(ast.Module(body=nodes,type_ignores=[]),'<frozen-functions>','exec'),env);return env
qenv={'comb':comb,'lg':lg,'M':M,'A':A,'G':G,'PHI':Phi,'asP':asp}
extract(q173('recalc.py'),{'rankcost','dots','closed','k2cost','pre7','after7'},qenv)
rankcost,dots,closed,k2,pre7,after7=[qenv[x] for x in ('rankcost','dots','closed','k2cost','pre7','after7')]
route={(int(z['dim_L']),int(z['rank']),z['component']):(j,parse(z['exact_coeff_c0_to_c4'])) for j,z in enumerate(rows(q173('route_components.tsv')),2) if z['N']=='7' and z['rank'].isdigit()}
heights={(int(z['dim_L']),int(z['rank'])):z for z in rows(q173('height_substitutions.tsv')) if z['N']=='7'}
layers={(int(z['dim_L']),int(z['r'])):z for z in rows(r1('inputs/ref/PT019-Q173-GPT-C-CP02/family_height_layers.tsv')) if z['N']=='7'}
prevcentre={(int(z['dim']),int(z['rank'])):z for z in rows(rb('result/shared_nrm_centre.tsv'))}
# All route arithmetic re-evaluated on original Q173 heights, not Q193 rank2 params.
slots=[];widths=[];zrrows=[];taurows=[];poolrows=[];controlrows=[]
def alloc(d,r,component,old,sub,candidate,why):
 j,v=route[d,r,component];assert cf(old)==cf(v),(d,r,component,ser(old),ser(v));delta=asp(old)-candidate;ok=ge(delta);slots.append((d,r,j,component,sub,ser(old),ser(candidate),ser(delta),'COVERED_CONDITIONAL' if ok else 'OPEN_DEFICIT',why));return ok
for (d,r),z in sorted(heights.items()):
 if r<3:continue
 a=int(z['A_bits']);x=B+int(layers[d,r]['x_bits_offset_from_b'])+1;w=B+1;T=6*(r-2);I=T+1;h=2*a+1;ue=3*(a+1+lg(r))+1
 old,W,V=pre7(r,a);assert (W,V)==(int(z['W_bits']),int(z['V_bits']));af,D=after7(r,a,W,V);assert D==int(z['D_bits']);H=a+W+D+lg(r)+12;bcw=4*H
 # Partition pre7's exact formula into disjoint subpools, verifying total.
 rankpool=15*rankcost(2,r,a)+6*rankcost(3,r,a)+6*rankcost(2,r,a+1)
 intcoords=12*comb(r,2)*(M(a,a)+A(h))+24*M(a,a)+12*A(h)
 fraccoords=54*Phi(h+2)+20*Phi(4*h+4)
 mker=2*r*M(a+1,a+1)+r*A(a+1)+k2(r,a+1)
 taupool=I*r*(r-1)*(M(W,W)+A(W))+I*r*(r-1)*M(W,W)+(T+2)*dots(6,r,a,W)+100*A(V)
 assert cf(old)==cf(rankpool+intcoords+fraccoords+mker+taupool)
 wp=ue+(T**(r-2)).bit_length()+lg(r-1);assert wp<=W
 # tau^0 and ^1 zero mul in abstract binary arithmetic, q>=2 uses q-1. Actual Python pow implementation OPEN.
 pmul=sum(max(0,q-1) for q in range(r-1));npow=I*r*(r-1);npowmul=I*r*pmul
 powcost=npowmul*M(W,W);termcost=npow*M(W,W);sumcost=npow*A(W)
 dotcost=(I+1)*dots(6,r,a,W);guard=3*A(V) # pair absolute/equality, not historical STATS
 tauc=powcost+termcost+sumcost+dotcost+guard;assert ge(taupool-tauc)
 coordc=5*comb(r,2)*(2*M(a,a)+A(h))+5*(4*M(a,a)+2*A(h));assert ge(intcoords-coordc)
 frac=45*Phi(h+2)+16*Phi(4*h+4);assert ge(fraccoords-frac)
 mcost=2*r*M(a+1,a+1)+r*A(a+1)+k2(r,a+1)
 assert alloc(d,r,'UMN-r7 pre-W6',old,'rank+coords+direction+kernel+tau',rankpool+coordc+frac+mcost+tauc,'retains entire rank/K2 candidate; abstract arithmetic only; signed domain, angle/order and control separate')
 for name,pool,cand in [('integer coords',intcoords,coordc),('Fraction coords/dedup',fraccoords,frac),('tau+final dot',taupool,tauc),('m and kernel',mker,mcost),('rank calls',rankpool,rankpool)]:poolrows.append((d,r,name,ser(pool),ser(cand),ser(pool-cand),'nonnegative'))
 taurows.append((d,r,T,I,I*r,npow,npowmul,6*I,6,ue,wp,W,V,ser(taupool),ser(tauc),ser(taupool-tauc)))
 # Common time denominator divides recovered t denominator; each product numerator<=D+W+a; partial sums add lg(r).
 # Preserve S2B 24 Phi for centre nrm; includes exact floor as one conservative Phi. New remaining arithmetic: r+1+6*(2r+4) Phi, row abs and sums twice.
 nrm_budget=24*Phi(bcw);assert int(prevcentre[d,r]['helper_budget'])==nrm_budget
 nc=(r+1+6*(2*r+4))*Phi(bcw); # r centre mul, rho F, per row dot(2r), rho*, compare, subtract, F(1,7)
 ints=(24*r+5)*A(H)+M(6,a+lg(r)); # 12 row sums of r abs/r adds + max five comparisons
 cc=nrm_budget+nc+ints
 assert alloc(d,r,'theta/rho safety after W6',af,'S2B helper 24Phi + remaining centre operations',cc,'common-denominator width, each dot sum has r multiplications and r additions; map abs not free')
 # C3 and ZR original Q160 models, preserve inherited sub-call residuals.
 La=C(a);LW=C(W);LD=C(D);Lu=w;Lrho=C(a+lg(r)+7)
 ck,Lmu=ns['comp_int_kernel_1row'](x,r);LX=2*Lmu+lg(r)
 if r>=4: cb,LR,_,_=ns['comp_lll'](LX,r-1,r)
 else: cb,LR,_,_=ns['comp_lagrange'](LX,r)
 cz,_,zs=ns['comp_zr'](r,LR,x,LD,LW,Lrho);Z=mx(*zs);Zq=4*Z+10
 c3,La2,Lx2=ns['comp_c3'](7,r,La,x,LR,Lu)
 # Bound strict ZR certificate by common denominator: theta_k det, t0 denominator D, x_i +/- x_j.
 # LR is a log envelope, determinant <= factorial(r-1)*2^((r-1)*LR); +3 includes integer bit/den choices.
 qbits=(r-1)*LR+lg(factorial(r-1))+D+x+3;assert ge(Zq-qbits)
 Hcl=Zq+w+6;Uq=qbits+w+6
 closurepool=closed(6,Zq,w,4)
 # two acceptance passes at L101 + outer L55; minsafe and eq at L56-57; 115 M in uniform H (3*30+25).
 clcost=115*M(Uq,Uq)+76*A(Uq);assert ge(closurepool-clcost)
 # Failure guard and C3 checks: use CP02 conditional failure bound and next height. Prior old C3 fail/ kernel/ product/solve/rank retained, not used as free credit.
 hb=int(layers[d,r]['b1_bits']);hB=int(layers[d,r]['C3_kernel_bits']);xn=B+int(layers[d,r-1]['x_bits_offset_from_b'])+1
 fb=2*hb+2*(a+lg(r)+7)+lg(r)+12
 # separately account n2, exact fail predicate, b1 gcd and dot, x' gcd, and modest numeric comparisons. No float/log credit.
 guards=r*M(hb,hb)+r*A(2*hb+lg(r))+5*Phi(fb)+r*G(hb)+r*(M(hb,x)+A(hb+x+lg(r)))+(r-1)*G(xn)+10*A(mx(xn,hb+x+lg(r),fb))
 guardpool=100*Phi(Zq)+4*r*G(x)+dots(6,r,La,x)
 assert ge(guardpool-guards)
 closold=closurepool+2*rankcost(6,r,La)+guardpool
 assert alloc(d,r,'ZR closure + failure checks',closold,'4 closure slots + separate guard pool + unchanged rank reserve',clcost+guards+2*rankcost(6,r,La),'hit and fail summed as old safe overcount; accept_strict plus dispatch closed/minsafe; inherited G6 conditional; diagnostic float excluded')
 for name,pool,cand in [('ZR hit closure all events',closurepool,clcost),('failure exact guards',guardpool,guards),('unallocated rank reserve',2*rankcost(6,r,La),2*rankcost(6,r,La))]:poolrows.append((d,r,name,ser(pool),ser(cand),ser(pool-cand),'nonnegative'))
 # C3 multiplication term is separately verified against actual child kernel width; old Lmu_b envelope kept.
 ckB,muB=ns['comp_int_kernel_1row'](LR,r);prodpool=6*(r-1)*r*(M(a+1,muB+1)+A(La2+1));prodc=6*(r-1)*r*(M(a,hB)+A(a+hB+lg(r)));assert ge(prodpool-prodc)
 assert cf(c3)==cf(route[d,r,'C3 (both hit/fail charged)'][1]);poolrows.append((d,r,'C3 matrix product only',ser(prodpool),ser(prodc),ser(prodpool-prodc),'nonnegative; other C3 callee costs remain inherited OPEN'))
 # Retain old C3 entire coefficient row (no claim of full primitive bound for its callee GJ).
 alloc(d,r,'C3 (both hit/fail charged)',c3,'matrix product subslot only; full old row retained',c3,'verified subslot; remaining callee solve/rank/IE require G6, not new proof')
 widths.append((d,r,a,str(x),h,ue,wp,W,V,D,H,bcw,hb,hB,str(xn),str(LR),str(qbits),str(Zq)))
 zrrows.append((d,r,str(qbits),str(Zq),ser(closurepool),ser(clcost),ser(closurepool-clcost),ser(guardpool),ser(guards),ser(guardpool-guards),'conditional, no net new arithmetic under old ZR bounds'))
 controlrows.append((d,r,'292/293/294,320/323/324/329/346/349/351',f'3+1+2+2+{r}+6+1','A(5) plus M(3,3)','OPEN global control reservation; not deducted from other slots'))
tab('slot_coverage','dim|rank|Q173_row|old_component|allocation|old_coeff_c0_to_c4|candidate_coeff_c0_to_c4|slack_coeff_c0_to_c4|status|condition',slots)
tab('subpool_coverage','dim|rank|subpool|old_coeff|candidate_coeff|slack_coeff|status',poolrows)
tab('layer_widths','dim|rank|a|k|coords_h|kernel_E_u|w_tight|W_old|V_old|D0_bits|H|centre_B|b1_failure_bits|C3_kernel_bits|k_next|LR_log_envelope|ZR_certificate_bits|old_ZR_certificate_cap',widths)
tab('tau_search','dim|rank|T|trials|sum_visits|pow_visits|abstract_pow_muls|dot_trials|final_dot|E_bits|w_tight|W_old|V_old|old_coeff|candidate_coeff|slack_coeff',taurows)
tab('zr_early_acceptance','dim|rank|q_new|q_old|old_4_closed_coeff|hit_all_checks_coeff|closure_slack|guard_pool|guard_candidate|guard_slack|status',zrrows)
tab('control_residuals','dim|rank|sites|count_candidate|price|status',controlrows)
# Source visit caps, arithmetic width and binding per remaining A station.
rs={1:[5,4,3],2:[4,3],3:[3],4:[],5:[]}
def cap(i,r):
 I=6*(r-2)+1
 if i in (257,258,259):return 5*comb(r,2)
 if 260<=i<=279:return 5
 if i in (281,282,283,284,285,286):return 4
 if i in (287,288,289,307,346):return r
 if i in (295,):return I*r
 if i in (296,297):return I*r*(r-1)
 if i in (298,299):return 6*I
 if i in (301,309,312,313,314,315,316,317,318,349):return 6
 if i==324:return int(r!=5)
 if i==347:return 6*(r-1)
 if i==348:return 6*r*(r-1)
 if i==352:return r-1
 return 1

def per(i):
 if i==295:return 'r-1 integer additions (incl initial zero)'
 if i==296:return 'q=0,1: zero abstract multiplications; q=2: one; q=3: two; actual pow implementation OPEN'
 if i in (298,301,343):return 'callee: r multiplications + r additions; comparison at separate site if present'
 if i==317:return 'callee: r Fraction multiplications + r Fraction additions; common denominator'
 if i==309 or i==314:return 'r integer additions; map(abs) separately r abs (not another fee on sum site)'
 if i==308:return '5 integer comparisons'
 if i==322:return 'callee: r integer squares + r additions (incl zero)'
 if i==347:return 'r integer additions incl zero'
 if i==359:return 'r-1 max comparisons; r abs map separately'
 if i==361:return 'callee: 18 mul + 12 mod + 6 sub + 14 comparisons; already in R7/LR2 endpoint pool'
 if i in (272,284,286):return 'constant -1 (LOAD_CONST), no executed integer negation'
 if i in (260,264,310,318):return 'one Fraction constructor under Phi model; child arithmetic separate'
 if i in (268,315):return 'call boundary only; callee separately charged'
 return 'one source numeric operation; control/diagnostic as classified'

def scope(i):
 if i in (257,258,259):return 'per coords visit, <= C(r,2) determinant trials; break/return at first nonzero'
 if 260<=i<=279:return 'per inP row, <=5; coords return once; signs short-circuit; float conversion separate'
 if 281<=i<=286:return 'per noninitial reps row, <=4; first row short-circuits'
 if 287<=i<=299:return 'per visited rank; tau trials <=6(r-2)+1; early success decreases'
 if i<=318:return 'per visited high-rank centre; successful assert-enabled path'
 if i in (320,329):return 'per visited rank; 329 includes terminal false test on descent to rank2'
 if i in (361,364,365,366,367):return 'only rank2 reached after all high ranks fail; not early ZR'
 return 'per failed ZR rank, exact guard passes and C3 descends'

def bounds(i):
 if i in (257,258,259,261,262,263,265,266,267):return ('a,a or 2a','2a+1','2a+1')
 if i in (260,264,268):return ('h=2a+1','2h+1 (Phi model)','h')
 if i in (269,270,271,275,277,278,279):return ('h and sign/zero','2(h+2)+1 (generic Phi)','h or bool')
 if i in (272,284,286):return ('constant -1','none','constant')
 if i in (281,285):return ('h,h','2h+1','2h')
 if i in (282,283):return ('2h,2h or 0','4h+1','4h+1 or bool')
 if i in (287,288,289):return ('a,1 or a,a','a+1','a+1')
 if i in (292,293,294,320,323,324,329,346,349,351):return ('<=5 bits (indices/r/T)','<=6','<=5 or bool')
 if i==296:return ('tau<=T, q<=r-2','bitlen(T^(r-2))','same')
 if i in (295,297):return ('E<=u_E, pow<=p_T or W','W (absolute sum envelope)','W')
 if i in (298,299,301):return ('a,W','a+W+lg(r)','V or bool')
 if i in (300,):return ('tau<=18, historical tau<=18 if only legal frozen calls','<=5','<=5')
 if i in (302,303,304):return ('V,V','V','V or bool')
 if i==307:return ('D0,W','2B_c+1 generic Phi','D0+W')
 if i in (308,309,314):return ('a or a+lg(r)','a+lg(r)','a+lg(r)')
 if i in (310,311,312):return ('rho<=a+lg(r)+6; row norm<=a+lg(r)','2B_c+1 generic Phi','a+lg(r)+6')
 if i in (313,315,316,317,318):return ('B_c=4H; centre dot uses common D0 denominator','2B_c+1 generic Phi; dot partial sums<=D0+a+W+lg(r)','B_c or bool')
 if i==322:return ('hb (Q173 CP02 failure envelope)','2hb+lg(r)','2hb+lg(r)')
 if i in (342,343,344):return ('hb,k','hb+k+lg(r)','hb+k+lg(r) or bool')
 if i in (347,348):return ('a,hB','a+hB+lg(r)','a+hB+lg(r)')
 if i in (352,353):return ('k_next,k_next','k_next (remainder)','k_next or bool')
 if i==355:return ('rank <=5','bool','bool; rank callee separately')
 if i in (358,359):return ('r<=5 or hb','<=3 or hb','<=3 or hb')
 if i==361:return ('endpoint certificate q and w','q+w+6 uniform old envelope','bool')
 if i in (364,365,366):return ('k_final','k_final+1','k_final+1')
 if i==367:return ('a_final+1 and 21','a_final+6','a_final+6')
 raise AssertionError(i)
controls={292,293,294,320,323,324,329,346,349,351}
logs={300,358,359,364,365,366,367};literal={272,284,286};edges={268,298,301,315,317,322,343,361}
# Fix draft widths/counts, with no imaginary detailed rows for the missing block.
audit=[];cross=[];dif=[]
for i,z in sorted(sel.items()):
 cls='RESERVE_CONDITIONAL' if i in controls else 'DIAGNOSTIC_RESIDUAL' if i in logs else 'LITERAL_MODEL_RESIDUAL' if i in literal else 'EDGE_CONDITIONAL' if i in edges else 'OLD_SLOT_CONDITIONAL'
 if i<=289:slot='Q173 pre7 L250-254: rank / integer coords / Fraction coords-dedup / m and K2 subpools'
 elif i<=304:slot='Q173 pre7 L255-259: tau + dot + pair check; historical max separately'
 elif i<=318:slot='Q173 after7 L261-265: centre with S2B 24Phi helper allocation preserved'
 elif i==361:slot='Q173 LR2 closure / Q194 R7 closure ledger, S2C endpoint counts; not ZR early hit'
 elif i>=358:slot='diagnostic arithmetic, no deletion; separate residual'
 elif i in (347,348):slot='Q160 bc160.py:240-251 comp_c3 prod; Q173 route C3 row (matrix subpool)'
 else:slot='Q173 L351 ZR closure+failure checks / Q160 comp_c3; rank/solve G6 remain conditional'
 if i in controls:slot+='; GLOBAL CONTROL OPEN (not fully allocated)'
 if i in literal:slot+='; local bytecode constant, runtime model only'
 if i in logs:slot='diagnostic numeric arithmetic / historical stats residual; no main fee deducted'
 n=[sum(cap(i,r) for r in rs[d]) for d in range(1,6)]
 if i==329:n=[4,3,2,0,0]
 if i in (361,364,365,366,367):n=[1,1,1,0,0]
 ow,raw,st=bounds(i);reason='source cap and conditional pool; no new net fee claimed'
 if i in missing:reason='missing Qwen row: independently reconstructed from frozen source; summary class only'
 elif i in (295,296,297,299):reason='Qwen NEW -> old pre7 explicit tau arithmetic; no net addition in abstract model'
 elif i==313:reason='right Fraction depends on recovered time denominator, not rho width alone'
 elif i==316:reason='subtract 1/7: denominator can grow by factor 7; do not use max denominator alone'
 elif i==361:reason='rank2 closure only; separate early ZR closure event at 101'
 elif i in (346,349,351,320,323,324,329):reason='source control count verified; reservation still OPEN'
 elif i in (342,343,344,352,353,355):reason='failure side and post-descent k_next; not table k'
 elif i==322:reason='n2 is exact integer dot-of-self, not free; local fail_bound body separate'
 elif i==300:reason='tau bounded historical max only for legal frozen calls; dictionary/runtime OPEN'
 if cls!=classes[i] or i in missing or i in {313,316,361,322,352,347,348,317,300,329}:dif.append((i,z['file_line'],classes[i],cls,reason))
 audit.append((i,z['site_id'],z['file_line'],z['function'],z['source_expr'],z['primitive'],classes[i],cls,','.join(map(str,n)),scope(i),per(i),ow,raw,st,slot,obs[z['site_id']], 'Qwen detailed row + source' if i in draft else 'GPT-C only; summary class',reason,'TEST/conditional'))
for i in sorted(qset-rem):
 name,p=prior[i];cross.append((i,aa[i]['site_id'],name,classes[i],p['disposition'],obs[aa[i]['site_id']],'previously charged; do not repeat'))
tab('audit_77','ordinal|site_id|file_line|function|expression|primitive|qwen_summary_class|disposition|cap_dim1_to_5|entry_condition|primitive_expansion|operand_bits|raw_temp_bits|stored_bits|old_slot_locator|observed_executions|draft_provenance|note|status',audit)
tab('qwen_differences','ordinal|file_line|qwen_class|GPTC_class|difference',dif)
tab('previous_24_crosscheck','ordinal|site_id|previous_stage|qwen_class|previous_disposition|observed|status',cross)
# A268 partition; preserve historical classifications and separate OPEN annotations.
new={int(x[0]):x for x in audit};assert len(new)==77
tab('A268_completion','ordinal|site_id|file_line|stage|disposition|original_status|evidence',[(i,z['site_id'],z['file_line'],prior[i][0] if i in prior else 'S2D',prior[i][1]['disposition'] if i in prior else new[i][7],z['original_status'],'audited TEST/conditional; not closure') for i,z in sorted(aa.items())])
# Frozen cases: count real high-rank visits and early closures by rank, and check all 77 source caps per category.
cases=json.loads(c2('result/cases.json'));events=defaultdict(Counter);hits=[]
for case in cases:
 res=case['result']
 if not isinstance(res,dict) or not case['category'].startswith('natural-dim'):continue
 group=case['category'];ev=events[group];ev['dispatch']+=1
 for log in res['log']:
  m=re.match(r'rank ([345]): ZR (failed|output)',log)
  if m:
   rr=int(m[1]);ev[f'visit{rr}']+=1;ev[f'{m[2]}{rr}']+=1
  elif log.startswith('rank 2:'):ev['end2']+=1
 if res['how'].startswith('ZR'):hits.append(case)
assert sum(sum(v[f'visit{r}'] for r in (3,4,5)) for v in events.values())==31
assert sum(sum(v[f'failed{r}'] for r in (3,4,5)) for v in events.values())==28
assert len(hits)==3 and sum(v['end2'] for v in events.values())==14
for i,n in [(327,3),(334,3),(361,14)]:assert obs[allgap[i]['site_id']]==n
checks=[]
for i,z in sorted(sel.items()):
 for group,ev in sorted(events.items()):
  if i in (361,364,365,366,367):upper=ev['end2']
  elif i==329:upper=sum(ev[f'visit{r}'] for r in (3,4,5))+ev['end2']
  elif i>=322 and i!=329:upper=sum(ev[f'failed{r}']*cap(i,r) for r in (3,4,5))
  else:upper=sum(ev[f'visit{r}']*cap(i,r) for r in (3,4,5))
  # Q190 group categories include natural dim1/2/3; other groups do not enter g2 on this frozen run.
  actual=groups[z['site_id']][group];assert actual<=upper,(i,group,actual,upper);checks.append((i,group,actual,upper,'PASS'))
 assert sum(groups[z['site_id']][k] for k in events)==obs[z['site_id']],(i,groups[z['site_id']])
tab('event_counts','category|dispatches|visit5|visit4|visit3|fail5|fail4|fail3|hit5|hit4|hit3|rank2',[(k,v['dispatch'],*[v[f'visit{r}'] for r in (5,4,3)],*[v[f'failed{r}'] for r in (5,4,3)],*[v[f'output{r}'] for r in (5,4,3)],v['end2']) for k,v in sorted(events.items())])
tab('event_count_checks','ordinal|group|observed|conditional_upper|status',checks)
# Explicitly distinguish acceptance events from fees. All early hit passes once, outer dispatch always.
ce=[('ZR','g2cl7.py:101 -> L91 -> d4cl7.py:23','1 on hit',18,12,6,14,'closed pass, nested in strict wrapper'),('ZR','g2cl7.py:91 strict all','1 on hit',18,12,6,12,'strict pass (no repeated 0<a<D)'),('ZR','dispatch7.py:55','1',18,12,6,14,'shared outer closed pass; assign ZR only here'),('ZR','dispatch7.py:56-57','1',13,12,6,12,'minsafe includes two products+mods per row, 6 inner/5 outer comparisons, final scale and equality'),('LR2/R7','g2cl7.py:118','1 only rank2','18','12','6','14','already Q194/S2C; no ZR early fee')]
tab('closure_event_ledger','route|source|event_cap|mul|mod|sub|compare|owner',ce)
# Local frozen helper replays; no dispatch substitution or claim of natural reachability.
fr={n:c2('input/frozen/'+n) for n in ('m2_first.py','chain6.py','zrd4.py','g1.py')}
m=SimpleNamespace(**extract(fr['m2_first.py'],{'rank_exact','int_kernel'},{'Fr':F}))
ch=extract(fr['chain6.py'],{'dot'},{'F':F});dot=ch['dot']
d4=SimpleNamespace(**extract(c2('input/src/cl7chain_v4/d4cl7.py'),{'ok'},{}))
ze=extract(fr['zrd4.py'],{'n2'},{})
genv={'F':F,'floor':floor,'gcd':gcd,'math':math,'itertools':itertools,'ROWS':6,'M':m,'dot':dot,'n2':ze['n2'],'d4':d4,'STATS':{'tau':0}}
extract(source,{'nrm','w6','umn_r7','accept_strict','fail_bound'},genv)
accept=genv['accept_strict'];hitreplay=[]
minsafe=extract(c2('input/src/cl7chain_v4/dispatch7.py'),{'minsafe'},{})['minsafe']
dom=extract(c2('input/src/cl7chain_v4/dom7.py'),{'_c','_isint','rank','check_u','check_Ax'},{'gcd':gcd,'F':F,'DomainError7':ValueError,'CNT':{}})
for case in hits:
 res=case['result'];u=case['u'];a0=res['a'];D0=res['D'];ok=d4.ok(u,a0,D0);strict=accept(u,a0,D0);assert ok and strict and (7*minsafe(u,a0,D0)==D0)==res['eq']==False
 hitreplay.append((case['id'],case['category'],res['how'],str(u),a0,D0,ok,strict,'frozen certificate acceptance replay; not full dispatch'))
assert d4.ok([1,2,3,4,5,6],1,7) and not accept([1,2,3,4,5,6],1,7)
hitreplay.append(('boundary','local','closed not strict','[1,2,3,4,5,6]',1,7,True,False,'local equality guard test; no natural route claim'))
tab('zr_acceptance_replay','case|category|route|u|a|D|closed|strict|scope',hitreplay)
# Verify -1 is compiler constant, not a dynamic negation (nested coords functions included).
code=genv['umn_r7'].__code__;inst=list(dis.get_instructions(code));constneg=[x for x in inst if x.opname=='LOAD_CONST' and x.argval==-1];assert len(constneg)>=3
lit=[(i,'g2cl7.py:'+str(60 if i==272 else 64),sys.version.split()[0],'LOAD_CONST -1','no dynamic negation at this source site') for i in (272,284,286)];tab('literal_recheck','ordinal|source|python|bytecode|status',lit)
# Independent exact counterexample for FLOAT ANGLE tie: legal local A,x,u shape, not proved natural dispatch.
# A2=(Q,1,0), A3=(Q+1,1,0). Exact order A3 before A2; double tie uses k index, takes A2 then m=A3.
fp=[]
for e in (55,60,100):
 Q=1<<e;AA=[[1,0,0],[0,1,0],[Q,1,0],[Q+1,1,0],[0,0,1],[1,0,1]];xx=[1,2,2*Q];uu=[dot(a,xx) for a in AA];assert uu==sorted(set(uu)) and gcd(*uu)==gcd(*xx)==1 and m.rank_exact(AA)==3
 dom['check_Ax'](uu,AA,xx,3,'local-angle-probe',True)
 f1=math.atan2(float(F(1)),float(F(Q)));f2=math.atan2(float(F(1)),float(F(Q+1)));assert f1==f2 and F(1,Q+1)<F(1,Q)
 bad=[AA[0][j]+AA[2][j] for j in range(3)];good=[AA[0][j]+AA[3][j] for j in range(3)];assert bad==AA[3] and all(m.rank_exact([good,row])==2 for row in AA)
 try:genv['umn_r7'](AA)
 except AssertionError as ex:
  tb=ex.__traceback__
  while tb.tb_next:tb=tb.tb_next
  assert tb.tb_lineno==67,(tb.tb_lineno,ex)
 else:raise AssertionError('expected local angle failure')
 fp.append((e,str(AA),str(xx),str(uu),f1.hex(),f2.hex(),str(bad),str(good),'L67 AssertionError','actual DOM.check_Ax passes; local rank3 only; no E7/not-(d) or dispatch-lift reachability claim'))
tab('fp_order_local_counterexamples','e|A|x|u|angle_A2_hex|angle_A3_hex|float_order_m|exact_order_m|frozen_outcome|scope',fp)
# Real selector directly attached, not loader. Positive centre examples with small ranks; verify exact safety.
centres=[];tauprobe=[]
with tempfile.TemporaryDirectory() as td:
 path=Path(td)
 for name in ('selector.py','lattice.py','poly45.py','finite.json'):(path/name).write_bytes(q166('inputs/a49/'+name))
 sys.path.insert(0,td);import selector
 # use actual A49 wrapper domain separately, selector direct as in S2C
 env={'F':F,'math':math,'CNT':Counter(),'REC':[],'MAXIN':defaultdict(int),'CL':SimpleNamespace(a49_select=selector.select)}
 extract(c2('input/src/cl7chain_v4/cl7bind.py'),{'a49_w6'},env);env['A49Domain']=ValueError
 genv['CLB']=SimpleNamespace(a49_w6=env['a49_w6'])
 for r in (3,4,5):
  for s in (1,2,3,4):
   AA=[[int(i==j) for j in range(r)] for i in range(r)]
   for k in range(6-r):AA.append([s+k+1,0]+[1]+[0]*(r-3))
   assert m.rank_exact(AA)==r
   genv['STATS']['tau']=0;th,rho,L=genv['umn_r7'](AA);tau=genv['STATS']['tau'];assert tau<=6*(r-2)
   assert all(rho*sum(map(abs,row))<=genv['nrm'](dot(row,th))-F(1,7) for row in AA)
   centres.append((r,s,str(AA),str(th),str(rho),L,tau,'PASS actual UMN-r7 + direct pinned selector, local centre only'))
 sys.path.pop(0)
tab('centre_replay','rank|sample|A|theta|rho|L|tau|status',centres)
tab('input_verification','scope|file|sha256|status',verified)
tab('local_environment','python|fractions_sha256|float_mant_dig|assertions_enabled|scope',[(sys.version.split()[0],sha(Path(inspect.getfile(F)).read_bytes()),sys.float_info.mant_dig,__debug__,'local TEST only; no CPython C implementation or Q201 tight TR certification')])
# Maintain explicitly named residuals and distinction from original B/C/D set.
opens=[('A10-01','g2cl7.py:61,62,67; 273/274/276/280/290','CONFIRMED LOCAL FAILURE','3 exact-source local counterexamples; natural dispatch reachability OPEN; separate from umn.py rank2'),('A10-02','327/334; L91/101','EVENT OMISSION, CONDITIONAL OLD FEE COVER','old Q173 per-layer 4 closures; add events, no net new if ZR widths hold; G6/runtime OPEN'),('A10-03','295/296/297/299','OLD SLOT CONDITIONAL','Q173 pre7 explicit tau search; pow implementation OPEN'),('A10-04','L84-88,339','PARTIAL OUTER CHECK','rank4 four Fraction arithmetic + comparison; float sqrt diagnostic OPEN; exact fail guard budget checked'),('A10-05','255/256/290/291/319/321/328/330/331/332/345/350/354/360','CALLEE BINDING CONDITIONAL','prior S1/Q201 and Q173 aggregate; solve/rank/IE/LLL/ZR G6 still OPEN; no duplicate fee'),('A10-06','Q058 frozen module bytes','SOURCE RECEIVED AND PINNED','actual callee source present, not full primitive proof'),('A10-07','272/284/286; Fraction internals','LOCAL BYTECODE VERIFIED','actual gcd/pow/Fraction C costs and TR implementation binding OPEN'),('A10-08','all 101','SITE SET RECONCILED','72 Qwen detailed rows received; 29 local audits; 24 S2B retained; 77 S2D; global control OPEN'),('OTHER','410 / 407 / T6','OPEN','Q201 410 separate candidate, sorting worst-case and rank2 FP order; no S3/S4/T6 performed')]
tab('open_register','item|source|disposition|remaining',opens)
summary=[('A268_total',len(aa)),('prior_A',len(prior)),('S2D_new',len(sel)),('A_remaining',len(set(aa)-set(prior)-set(sel))),('Qwen_summary',len(classes)),('Qwen_detail',len(draft)),('Qwen_missing',len(missing)),('Qwen_previous',len(cross)),('input_checks',len(verified)),('full_old_component_checks',len(slots)),('subpool_checks',len(poolrows)),('event_cap_checks',len(checks)),('early_hit_replay',len(hits)),('local_centres',len(centres)),('FP_local_failure',len(fp)),('full_dispatch_replay',0)]
summary+=list(('S2D_'+k,v) for k,v in sorted(Counter(x[7] for x in audit).items()))
tab('summary','metric|value',summary)
print('\n'.join(f'{k}: {v}' for k,v in summary))
