#!/usr/bin/env python3
"""Q199 S2A. Offline, standard-library, source-level conditional audit (40/268).
Usage: python3 -I -S -B recalc.py [output_dir]. Inputs immutable; no full-chain execution.
"""
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO,StringIO
from collections import Counter
from fractions import Fraction as F
import hashlib,csv,re,sys,ast,math,builtins,dis
ROOT=Path(__file__).resolve().parent; IN=ROOT/'inputs'
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'result'; OUT.mkdir(parents=True,exist_ok=True)
sha=lambda x:hashlib.sha256(x).hexdigest()
def tsv(b):return list(csv.DictReader(StringIO(b.decode()),delimiter='\t'))
def tab(n,cols,data):
 with (OUT/(n+'.tsv')).open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(cols.split('|'));w.writerows(data)
def mf(b):return {p.removeprefix('*').removeprefix('./'):h for h,p in (l.split(maxsplit=1) for l in b.decode().splitlines())}
s1path=IN/'PT019-Q199-GPT-C-S1.zip'; assert sha(s1path.read_bytes())=='2b2b1fa1070decf5e1ae2acfc08383fabaefbf6d7ad352f71c997ed9b73494b5'
s1=ZipFile(s1path); assert s1.testzip() is None
rd=lambda p:s1.read('PT019-Q199-GPT-C-S1/'+p)
vr=[]
for p,h in mf(rd('SHA256SUMS')).items():assert sha(rd(p))==h,p;vr.append(('S1 member',p,h,'MATCH'))
q=ZipFile(BytesIO(rd('inputs/PT019-Q199-PACK.zip'))); assert sha(rd('inputs/PT019-Q199-PACK.zip'))=='9d75e04ab2569b7b09de4496e66c4bc88ee64ae7fa31e0bd942815bb66b67856';assert q.testzip() is None
for row in tsv(rd('inputs/reference_provenance.tsv')):assert sha(rd('inputs/'+row['copy']))==row['member_sha'],row['copy']
for row in tsv((IN/'extra_provenance.tsv').read_bytes()):
 h=sha((IN/row['copy']).read_bytes());assert h==row['member_sha']==mf((IN/row['manifest']).read_bytes())[row['manifest_path']];vr.append(('prior archive selected member',row['member'],h,'MATCH; parent pin in provenance; not full parent verification'))
ref=lambda p:tsv(rd('inputs/ref/'+p)); qr=lambda p:tsv(q.read(p)); extra=lambda p:tsv((IN/p).read_bytes())
G={int(r['ordinal']):r for r in qr('q194/gap_classification.tsv')}; aa={i:r for i,r in G.items() if r['category']=='a'}; assert len(aa)==268
S={r['site_id']:r for r in ref('PT019-Q190-A06-CP2/g6_sites.tsv')}; obs=Counter()
for r in ref('PT019-Q190-A06-CP2/g6_counts.tsv'):obs[r['site_id']]+=int(r['executions'])
for i,r in aa.items():
 p=r['file_line'].split(':')[0];b=rd('inputs/src/'+p);assert sha(b)==r['version_sha256'];assert S[r['site_id']]['source_expr']==r['source_expr'];assert obs[r['site_id']]==int(r['observed_executions'])
 m=re.search(r':(\d+):(\d+)-(\d+):(\d+):\d+$',r['site_id']);l,c,ll,cc=map(int,m.groups());ls=b.decode().splitlines();span='\n'.join([ls[l-1][c:]]+ls[l:ll-1]+[ls[ll-1][:cc]]) if l!=ll else ls[l-1][c:cc]
 assert span==r['source_expr'],(i,span,r['source_expr'])
sel={i:r for i,r in aa.items() if r['file_line'].split(':')[0] in ('dom7.py','dispatch7.py','plane7.py')}; assert len(sel)==40
assert Counter(r['file_line'].split(':')[0] for r in sel.values())=={'dom7.py':12,'dispatch7.py':15,'plane7.py':13}
route=ref('PT019-Q173-GPT-C/route_components.tsv'); H=ref('PT019-Q173-GPT-C-CP02/family_height_layers.tsv'); heights={(int(r['dim_L']),int(r['r'])):(int(r['A_bits']),int(r['x_bits_offset_from_b'])) for r in H if r['N']=='7'}
params={int(r['dim']):r for r in extra('PT019-Q194-GPT-C-S3-result_family_parameters.tsv')}
R7P2=ref('PT019-Q177-GPT-C-CP02/primitive_cost.tsv');R7P3=extra('PT019-Q177-GPT-C-CP03-primitive_cost.tsv');closure=ref('PT019-Q194-GPT-C-S3/closure_primitives.tsv')
def rloc(d,comp):
 x=[(i,r) for i,r in enumerate(route,2) if r['N']=='7' and r['dim_L']==str(d) and r['component']==comp];return x
def rlocall(comp):return 'Q173 CP04 route_components.tsv rows '+','.join(str(i) for d in range(1,6) for i,r in rloc(d,comp))+' ['+comp+']'
def p2loc(fn):return 'Q177 CP02 primitive_cost.tsv rows '+','.join(str(i) for i,r in enumerate(R7P2,2) if r['model']=='V2' and fn(r))
def p3loc(fn):return 'Q177 CP03 primitive_cost.tsv rows '+','.join(str(i) for i,r in enumerate(R7P3,2) if r['model']=='V2' and fn(r))
DOM=rlocall('K1 and dispatch domain')+'; '+rlocall('rank2 domain and threshold')
E=(1,1,1,1,1);D4=(0,0,0,1,0);D5=(0,0,0,0,1);D45=(0,0,0,1,1);D123=(1,1,1,0,0)
# Exact source-level legal-success schedules. All high failures used for cap; early ZR skips certify.
schedules={1:[('entry','dispatch',None,True),('entry','chain_zr',5,True),('rank2','certify',2,False)],2:[('entry','dispatch',None,True),('entry','chain_zr',4,True),('rank2','certify',2,False)],3:[('entry','dispatch',None,True),('entry','chain_zr',3,True),('rank2','certify',2,False)],4:[('entry','dispatch',None,True),('rank2','certify',2,False)],5:[('entry','dispatch',None,True),('entry','reduce12',None,True),('entry','reduce12.out',2,True),('rank2','certify',2,False)]}
UC=tuple(len(schedules[d]) for d in range(1,6));GC=tuple(sum(g for _,_,_,g in schedules[d]) for d in range(1,6));AC=tuple(sum(r is not None for _,_,r,_ in schedules[d]) for d in range(1,6));RS=tuple(sum(r or 0 for _,_,r,_ in schedules[d]) for d in range(1,6))
assert (UC,GC,AC,RS)==((3,3,3,2,4),(2,2,2,1,3),(2,2,2,1,2),(7,6,5,2,4))
mult=lambda v,n:tuple(n*x for x in v)
# Positive-coefficient polynomials in w=bit_length(max u), NOT Q173 b=log2 max u.
class P:
 def __init__(self,x):self.c=tuple(x) if isinstance(x,(list,tuple)) else (int(x),)
 def __add__(self,y):
  y=y if isinstance(y,P) else P(y);n=max(len(self.c),len(y.c));return P([(self.c[i] if i<len(self.c) else 0)+(y.c[i] if i<len(y.c) else 0) for i in range(n)])
 __radd__=__add__
 def __neg__(self):return P([-v for v in self.c])
 def __sub__(self,y):return self+(-y if isinstance(y,P) else -P(y))
 def __mul__(self,y):
  y=y if isinstance(y,P) else P(y);r=[0]*(len(self.c)+len(y.c)-1)
  for i,a in enumerate(self.c):
   for j,b in enumerate(y.c):r[i+j]+=a*b
  return P(r)
 __rmul__=__mul__
 def __pow__(self,n):
  p=P(1)
  for _ in range(n):p=p*self
  return p
 def coeff(self):return self.c+(0,)*(5-len(self.c))
 def s(self):return ','.join(map(str,self.coeff()))
 def subst(self,p):
  r=P(0)
  for c in reversed(self.c):r=r*p+c
  return r
 def ge0(self):return all(c>=0 for c in self.c)
w=P([0,1]); A=lambda x:x+1; M=lambda x,y:(x+1)*(y+1); G0=lambda x:(2*x+1)*(x+1)**2; Phi=lambda x:32*x**3+116*x*x+148*x+64
lg=lambda r:(r-1).bit_length(); rankcost=lambda r,a:(18*r+5*r*(1+2*r))*Phi(4**r*a+(4**r-1)//3)
def dotcost(r,a,x):return 6*r*(M(a,x)+A(a+x+lg(r)+2))+6*A(a+x+lg(r)+2)
def domcost(r,a,x):return 6*G0(w)+r*G0(x)+dotcost(r,a,x)+rankcost(r,a)+100*A(a+x+w+10)
# Explicit disjoint reservation: at most 3 entry domcosts and at most 1 of 3 endpoint domcosts.
# Preserve extra K1/control reserve; no reallocation of unreviewed slots to a purported net savings.
alloc=[]; frows=[]; slots=[]; widths=[]; reserves=[]
for d in range(1,6):
 r0=6-d if d<=3 else 2;a0,xoff=heights[d,r0]; ae,xe=heights[d,2]
 epold=3*domcost(2,ae,w+xe)+100*A(w+xe+ae+32)
 entryold=12*G0(w)+100*M(2*w+100,2*w+100)+200*A(2*w+100)+3*domcost(r0,a0,w+xoff)
 for comp,val in [('K1 and dispatch domain',entryold),('rank2 domain and threshold',epold)]:
  z=rloc(d,comp);assert len(z)==1;rowno,old=z[0];expected=tuple(int(v) for v in old['exact_coeff_c0_to_c4'].split(','));assert val.subst(w+1).coeff()==expected,(d,comp,val.subst(w+1).coeff(),expected)
  slots.append((d,comp,rowno,val.s(),val.subst(w+1).s(),old['exact_coeff_c0_to_c4'],'MATCH'))
 used={'entry':P(0),'rank2':P(0)}; calls=Counter(); totals=Counter()
 for stage,site,r,g in schedules[d]:
  ar,off=(a0,xoff) if stage=='entry' else (ae,xe);rr=r0 if stage=='entry' else 2;x=w+off
  cap=domcost(rr,ar,x);calls[stage]+=1
  ug=(6*G0(w) if g else P(0));uctrl=11*A(w)+5*A(3)+(A(w) if g else 0)
  cost=ug+uctrl
  if r is not None:
   assert rr==r
   Xg=r*G0(x);dot=dotcost(r,ar,x);rank=rankcost(r,ar)
   # index i!=r 6r times; rank increment r times; final gcd x compare; rank result compare.
   ctrl=7*r*A(3)+A(x)+A(3)
   cost+=Xg+dot+rank+ctrl
   widths.append((d,site,r,ar,off,4**r*ar+(4**r-1)//3,6*r,'a+x+ceil_log2(r)+2','2*beta+1 for Fraction; partial dot sum <= a+x+ceil_log2(r) bits; add margin +2'))
  assert (cap-cost).ge0(),(d,site,(cap-cost).s())
  used[stage]+=cost;alloc.append((d,stage,site,r if r else 'u-only',int(g),ar,off,cap.s(),cost.s(),(cap-cost).s(),'one distinct domcost slice; full rank conditional; allocation NOT net savings'))
  totals['gcd_u']+=6*g;totals['gcd_x']+=r or 0;totals['mul']+=6*(r or 0);totals['add']+=6*(r or 0);totals['compare_ax']+=6 if r else 0
 assert calls['entry']<=3 and calls['rank2']==1
 # Branch counts, including tuple membership at most 3 integer equality tests; no repeated branch test on return.
 dispatch_ctrl=1+3+int(d<=3)+int(d>=4)+int(d==5)
 # 200A reserve is distinct from 3 domcost, but remaining K1/other controls are not allocated yet.
 assert (200*A(2*w+100)-dispatch_ctrl*A(3)).ge0()
 # 21L log for dim4/5 pre-threshold endpoints; original x width w+21 from CP02.
 logpoly=(3*A(w+21)+M(5,21)) if d>=4 else P(0)
 reserves.append((d,dispatch_ctrl,(dispatch_ctrl*A(3)),(200*A(2*w+100)).s(),logpoly.s(),'branch controls provisional reserve; logging arithmetic separate, not a declared net addition; K1/other users still audit'))
 frows.append((d,UC[d-1],GC[d-1],AC[d-1],RS[d-1],totals['gcd_u'],totals['gcd_x'],totals['mul'],totals['add'],totals['compare_ax'],6*RS[d-1],RS[d-1],used['entry'].s(),used['rank2'].s(),'max normal path; cold=hot; standalone modes excluded'))
# Review entries. Every site has source count, operand/storage/raw, old slot, condition and disposition.
D={}
def put(i,scope,n,ops,operand,raw,storage,slot,status,rest):D[i]=(scope,n,ops,operand,raw,storage,slot,status,rest)
for i,n,expr in [(155,E,'1 equality'),(157,E,'tuple membership 1..3 equality comparisons, not just one'),(158,D123,'1 subtraction'),(163,D45,'1 equality'),(172,D5,'1 equality')]:
 put(i,'dispatch branch',n,expr,'<=3 bits','<=4 bits for subtraction; compare no numeric temp','<=3 bits or bool',rlocall('K1 and dispatch domain')+'; Q173 recalc.py:319 200A(2w+100)','RESERVE_CONDITIONAL','reserve allocation proposed; compete only after other K1/control users audited')
for i in (168,169,170,171,177,178,179,180):
 n=D4 if i<177 else D5; prod=i in (171,180);add=i in (169,178)
 put(i,'log expression after successful rank2, before final dispatch closure',n,'1 mul' if prod else '1 add' if add else '1 abs','5 and 21 bits (21,L)' if prod else 'x_pre<=w+21, not table-only k','<=26 bits' if prod else '<=w+22' if add else '<=w+21','same as raw','diagnostic residual; source dispatch7 L47/L52; Q173 CP02 x offset 21; Q192 L<=2P','DIAGNOSTIC_RESIDUAL','numeric term nonzero; logs/string conversion/history/runtime separate; candidate 3A(w+21)+M(5,21) per dim4/5')
for i,loc,ar in [(182,'dispatch7.py:55','D4.ok: 18 products,12 mod,6 sub,14 compare'),(183,'dispatch7.py:28,56-57','minsafe:12 products,12 mod,6 sub,11 min compares; L57 1 product+1 eq')]:
 put(i,'final shared closure; ZR/LR2/table successful exits',E,ar,'certificate q and raw u width w; R7 Q194 per-family q_accept/u_bits','a*v<=q+w; mod remainder<=q; 7r<=q+3','bool or m<=q','Q194 S3 closure_primitives.tsv exact source '+loc+'; Q173 recalc.py:240-243,351,363 (non-table)','EDGE_CONDITIONAL','zero charge at boundary, not body; R7 exact counts verified; LR2/ ZR old width conditional, ZR continuous beta OPEN')
for i,n,expr,op,raw,store in [
(188,mult(RS,6),'6 integer index comparisons per accepted pivot','i,r<=5: 3 bits','no numeric temp','bool'),(193,RS,'1 increment per pivot','r<=4 before increment: 3 bits','<=4 bits','<=3 bits'),
(199,mult(UC,6),'6 positivity comparisons/check_u','u width w','no numeric temp','bool'),(201,mult(UC,5),'5 order comparisons/check_u','u width w','no numeric temp','bool'),(202,mult(UC,5),'5 index additions/check_u','k<=4,1: 3 bits','<=4 bits','<=3 bits'),(204,mult(GC,6),'6 gcd iff need_gcd=True','g<=max u, v width w','Euclid remainder <=w; cost G0(w) conditional','g<=w'),(205,GC,'1 gcd!=1 iff need_gcd=True','g width w','no numeric temp','bool'),(216,RS,'r gcd per check_Ax even need_gcd=False','g,z width x=w+offset; sign normalization conditional','Euclid remainder <=x; G0(x)','g<=x'),(217,AC,'1 g!=1 per check_Ax','g width x','no numeric temp','bool'),(219,AC,'1 list inequality: <=6 integer comparisons; not 6r','dot and u <=max(w,a+x+ceil_log2 r)','no numeric temp','bool'),(220,mult(AC,6),'6 sums; <=6r additions total incl initial 0','partial sums <=a+x+ceil_log2(r); sum is a macro','add width <=a+x+ceil_log2(r)+1','partial/final <=a+x+ceil_log2(r)'),(221,mult(RS,6),'6r integer products/check_Ax','a,x separately','<=a+x','<=a+x')]:
 put(i,'dom7 actual legal-success calls',n,expr,op,raw,store,DOM+'; Q173 recalc.py:232-239','OLD_SLOT_CONDITIONAL','separate reserve slices verified; S1 rank arithmetic retained; G0 abstract; builtins/container/C runtime not priced')
# R7 per-read/cold formulas. Use T=Q134 coarse total candidates; per-read uses actual N6 bound independently.
P2DED=p2loc(lambda r:'dedup coordinate equality'==r['primitive']);assert len([r for r in R7P2 if r['model']=='V2' and r['primitive']=='dedup coordinate equality'])==12
for i in (372,375):
 put(i,'R7 cold clip, shared dedup slot','<=2T clips; n or 2 tuple compares per clip','L60 <=n; L62 <=2, combined <=2(n+2) coordinate comparisons','2h+4 Fraction coordinate; vertex reset conditional','4h+9 under Phi_V2','bool',P2DED+'; Q197 sec1-2; Q188 24/24 dedup rows','OLD_SLOT_CONDITIONAL','signed count only; Fraction coordinate bound conditional; do not charge L60 and L62 full combined slot twice')
for i in (373,376):
 put(i,'R7 cold clip constant index','<=2T clips; <=n or 2 index evaluations per clip','literal -1 (AST unary site, compiled constant)','1 bit','none in frozen CPython bytecode','-1',P2DED+'; plane7 L60/L62; Q197 dedup count','LITERAL_MODEL_RESIDUAL','not a fresh arithmetic primitive in compiled source; if syntactic-op model is desired add A(1)*2T*(n+2), not both; container index runtime OPEN')
put(371,'R7 read egcd loop','<=2k+2 per read','one divmod per iteration; not two separate Euclid calls','a,b magnitude <=k; signed floor quotient <=k+1','2k conservative raw; quotient/remainder separate','quotient <=k+1; remainder <=k',p3loc(lambda r:r['group']=='egcd' and r['primitive'].startswith('divmod')),'OLD_SLOT_CONDITIONAL','Q177 CP03 Euclid count/width candidate, signed implementation cost separate; egcd call edge385 not added')
for i,what,n,slot in [(379,'first clip','<=T per cold',p2loc(lambda r:r['unit'].startswith('clip1_'))),(380,'second clip','<=T per cold',p2loc(lambda r:r['unit'].startswith('clip2_'))),(383,'check_family','1 per cold',p2loc(lambda r:r['unit']=='fixed_cold')),(384,'polygons','1 per cold',p2loc(lambda r:True)),(385,'egcd','1 per read',p3loc(lambda r:r['group']=='egcd')),(386,'family_prep','1 lookup/read; <=1 cold build',p2loc(lambda r:True)),(390,'read_prepared','1 per read',p3loc(lambda r:r['group'] in ('egcd','scan_polygon','hit')))]:
 put(i,'R7 cold/read edge',n,what+' call boundary','callee-specific h,k,S,N6','callee-specific; no new single Phi slot','callee result',slot,'EDGE_CONDITIONAL','body charged once only; cold/hot dictionary/container costs OPEN; no new numeric charge at call boundary')
put(389,'R7 binding u==Ax, u argument present','1 per read','<=6 integer equality comparisons; part of old 12 nonzero/matched compares','u width and Ax <=h+k+1','no numeric temp','bool',p3loc(lambda r:r['group']=='domain' and 'matched' in r['primitive']),'OLD_SLOT_CONDITIONAL','signed R7 domain; 6 of 12 old compares; no list equality second charge; list runtime OPEN')
assert set(D)==set(sel),(set(sel)-set(D),set(D)-set(sel))
# Dedup counted once, Q197 exact count agreement and old slot count per stage.
ded=[]
for i,r in enumerate(R7P2,2):
 if r['model']!='V2' or r['primitive']!='dedup coordinate equality':continue
 c,layer=map(int,re.fullmatch(r'clip([12])_(\d)',r['unit']).groups());n=4+2*(layer-1)+(c-1) # Q197 VC, +2 per completed strip, +1 first clip
 need=2*(n+2);old=int(r['count']);assert old>=need and r['max_input_bits']=='2*h+4' and r['max_raw_bits']=='4*h+9'
 ded.append((r['unit'],n,need,old,old-need,i,'Q197 count; Q177 Fraction width conditional; one shared slot for 372/375'))
assert len(ded)==12
# Constant indexing: compile the actual clip, inspect LOAD_CONST(-1), no unary negative on these lines.
clipnode=next(n for n in ast.parse(rd('inputs/src/plane7.py').decode()).body if isinstance(n,ast.FunctionDef) and n.name=='clip')
ns={};exec(compile(ast.Module(body=[clipnode],type_ignores=[]),'plane7-frozen-clip','exec'),ns)
negrows=[]
for line in (60,62):
 ins=[i for i in dis.get_instructions(ns['clip']) if i.positions and i.positions.lineno==line];assert any(i.opname=='LOAD_CONST' and i.argval==-1 for i in ins);assert not any(i.opname=='UNARY_NEGATIVE' for i in ins)
 negrows.append((line,'LOAD_CONST -1','no UNARY_NEGATIVE',sys.version.split()[0],'local bytecode check; AST instrumentation may report syntactic unary'))
# Q194 shared closure exact count/width/value, re-evaluate all 70 rows (5 families, 14 rows per final dispatch).
cr=[]
for r in closure:
 if not r['source'].startswith('dispatch7.py:'):continue
 d=int(r['dim']);p=params[d];qbits=int(p['q_accept_used']);ubits=int(p['u_bits']);a=int(r['operand_1_bits']);b=int(r['operand_2_bits']);kind=r['kind'];n=int(r['local_count']);v=(max(a,b)+1) if kind=='A' else (a+1)*(b+1)
 spec={'0<a<D':(2,qbits,qbits,'A'),'a*v':(12,qbits,ubits,'M'),'mod D':(12,qbits+ubits,qbits,'M'),'D-r':(6,qbits,qbits,'A'),'inner min':(6,qbits,qbits,'A'),'7*min':(6,3,qbits,'M'),'>=D':(6,qbits+3,qbits,'A'),'outer min':(5,qbits,qbits,'A'),'7*m':(1,3,qbits,'M'),'eq D':(1,qbits+3,qbits,'A')}
 assert (n,a,b,kind)==spec[r['primitive']],r
 assert int(r['site_calls'])==1 and v==int(r['cost_unit']) and n*v==int(r['charged_cost']);cr.append((d,r['source'],r['primitive'],n,a,b,qbits,ubits,v,n*v,'MATCH; shared only'))
assert len(cr)==70
for d in range(1,6):
 for src,mn,an in [('dispatch7.py:55',30,20),('dispatch7.py:28,56-57',25,18)]:
  r=[x for x in closure if int(x['dim'])==d and x['source']==src];assert len(r)==7
  assert sum(int(x['local_count']) for x in r if x['kind']=='M')==mn
  assert sum(int(x['local_count']) for x in r if x['kind']=='A')==an
# Model comparison only; do not alter old Q173/Q183 totals.
gcdcmp=[];r7fam=[]
for d in range(1,6):
 du=6*GC[d-1]*2*(w+1)**2; dx=P(0)
 for stage,site,r,g in schedules[d]:
  if r is not None:
   ar,off=heights[d,r];dx+=2*r*(w+off+1)**2
 gcdcmp.append((d,du.s(),dx.s(),(du+dx).s(),'G1=(2s+3)(s+1)^2; G0=(2s+1)(s+1)^2. Difference only if model changed; no repricing or net delta assertion'))
 p=params[d];h=int(p['h_bits']);k=int(p['k_bits']);Sbound=int(p['S_bound']);T=int(p['T_Q134']);N6=int(p['N6_used']);assert T==12*Sbound*Sbound+24*Sbound+24 and N6<=T
 r7fam.append((d,h,k,Sbound,T,N6,68*T,72*T,24*T+25,3,68*T,'Dedup 2(n+2)<=34 per clip (n<=15), old max 36; optional syntactic index A(1) not in main model; Q197 signed control already charged; cold only except read'))
diffs=[
 (182,'Q194 S2 count scope','table-only label','dispatch L55 all successful exits','R7 / LR2 / ZR separately priced; non-table inherited width remains conditional'),
 (183,'Q194 S2 count scope','table-only label','dispatch L56 all successful exits','minsafe not equal to D4.ok; L57 separate multiplication and equality'),
 (157,'macro vs primitive','one membership expression','<=3 integer comparisons','old reserve allocation candidate, not net increment'),
 (204,'Qwen gcd price','G1=(2s+3)(s+1)^2','Q173 G0=(2s+1)(s+1)^2','keep model variants separate; difference in gcd_model_comparison.tsv'),
 (219,'list inequality','<=6r ambiguous macro count','<=6 element comparisons; 1 list comparison site','dot products/adds separate, no extra list numeric price'),
 (220,'sum macro count','<=6r additions','6 sum calls, <=6r additions incl initial zero','CP2 observed 228 sums; 642 products; do not infer C implementation count'),
 (372,'dedup n','old CP02 stage n=5..16','Q197 VC n=4..15','each of 12 old slots has 2 coordinate comparisons slack; no price reduction'),
 (373,'literal source op','AST unary -1','local compiled LOAD_CONST -1','no fresh numeric unary runtime; index/container model separate'),
 (376,'literal source op','AST unary -1','local compiled LOAD_CONST -1','same; syntactic pricing alternative explicitly separate'),
 (171,'diagnostic coordinate scope','may be confused with threshold k<=26','x_pre<=w+21; L<=2P for dim4/5','3A(w+21)+M(5,21) total log numeric expression per matching dim; residual')]
# Replay frozen dom7 isolated: exact gcd and sum wrappers, not full CL7.
source=rd('inputs/src/dom7.py').decode();ns={'__name__':'dom7_local_frozen'};exec(compile(source,'dom7-frozen','exec'),ns);replay=[]
for r in (2,3,4,5):
 for bits in (1,5,32,64,128,256):
  for need in (True,False):
   B=1<<(bits-1);scale=1 if need else 2;sg=[1]+[(-1)**j for j in range(1,r)];x=[1]+[sg[j]*(B+j) for j in range(1,r)]
   mat=[[scale]+[scale*sg[j]*B*i**j for j in range(1,r)] for i in range(6)];u=[builtins.sum(a*z for a,z in zip(row,x)) for row in mat]
   ac=max(abs(v).bit_length() for row in mat for v in row);xc=max(abs(v).bit_length() for v in x);wc=max(u).bit_length();logs=[];slogs=[]
   def gd(a,b):
    v=math.gcd(a,b);logs.append((abs(a).bit_length(),abs(b).bit_length(),v.bit_length()));return v
   def su(it):
    vals=list(it);v=0;m=0
    for z in vals:v+=z;m=max(m,abs(v).bit_length())
    slogs.append((len(vals),max(abs(z).bit_length() for z in vals),m));return v
   ns['gcd']=gd;ns['sum']=su;ns['check_Ax'](u,mat,x,r,'local',need)
   assert len(logs)==r+6*need and len(slogs)==6 and all(n==r and p<=ac+xc and m<=ac+xc+lg(r) for n,p,m in slogs)
   assert all(max(p,q,t)<=wc for p,q,t in logs[:6*need]);assert all(max(p,q,t)<=xc for p,q,t in logs[6*need:]);assert ns['rank'](mat)==r
   replay.append((r,bits,int(need),ac,xc,wc,len(logs),len(slogs),sum(z[0] for z in slogs),max(z[2] for z in slogs),ac+xc+lg(r),'PASS; local frozen function only, not natural CL7'))
assert len(replay)==48
# Record the full A ledger so subsequent checkpoints have exact complement, no reclassification/deletion.
out=[]
for i,r in sorted(sel.items()):
 scope,n,ops,operand,raw,storage,slot,status,rest=D[i];n=','.join(map(str,n)) if isinstance(n,tuple) else n
 out.append((i,r['site_id'],r['file_line'],r['source_expr'],r['primitive'],r['function'],r['caller'],r['dim_rank'],r['execution_condition'],scope,n,ops,operand,raw,storage,slot,status,rest,r['observed_executions'],'TEST/conditional; author self-check'))
counts=Counter(v[7] for v in D.values()); assert sum(counts.values())==40
remaining=[(i,r['site_id'],r['file_line'],r['function'],r['primitive'],r['source_expr'],'NEXT_CHECKPOINT') for i,r in sorted(aa.items()) if i not in sel];assert len(remaining)==228
# Source counts and primitive counts deliberately distinct; observations not universals.
observed=[(i,r['site_id'],r['observed_executions'],obs[r['site_id']],r['observed_operand_bits'],r['observed_internal_bits'],'MATCH') for i,r in sorted(sel.items())]
for name,cols,data in [
('input_verification','kind|path|sha256|status',vr),
('audit_40','ordinal|site_id|file_line|expression|primitive|function|caller|dim_rank|original_condition|scope|source_execution_cap_d1_d5_or_formula|primitive_count|operand_width|raw_width|stored_width|old_slot_locator|disposition|remaining|observed_executions|evidence',out),
('remaining_A228','ordinal|site_id|file_line|function|primitive|expression|status',remaining),
('observed_reconciliation','ordinal|site_id|S2_obs|CP2_obs|operand_obs_bits|internal_obs_bits|result',observed),
('domain_family_counts','dim|check_u|check_u_gcd_true|check_Ax|sum_r|gcd_u|gcd_x|dot_mul|dot_add_incl_zero|Ax_integer_compare|rank_index_compare|rank_increment|entry_alloc_cost_coeff_w|rank2_alloc_cost_coeff_w|scope',frows),
('domain_slot_allocation','dim|stage|call|rank|need_gcd|A_bits|x_offset_from_w|allocated_domcost_coeff_w|assigned_cost_coeff_w|unused_slice_coeff_w|status',alloc),
('old_domain_coefficients','dim|component|route_table_row|rebuilt_coeff_w|rebuilt_coeff_b_w_eq_b_plus_1|old_exact_coeff_b|status',slots),
('domain_widths','dim|site|rank|A_bits|x_offset_from_w|rank_beta|dot_mul_cap|dot_slot_beta|raw_and_scope',widths),
('dispatch_reserves','dim|branch_primitive_cap|branch_cost|old_control_reserve_coeff_w|log_arith_candidate_coeff_w|scope',reserves),
('r7_dedup','stage|Q197_n_input|need_coordinate_compare|old_count|slack|CP02_row|scope',ded),
('literal_bytecode','source_line|instruction|check|python|scope',negrows),
('shared_closure','dim|source|primitive|count|operand1|operand2|q_accept|u_bits|unit|cost|status',cr),
('gcd_model_comparison','dim|G1_minus_G0_u_coeff_w|G1_minus_G0_x_coeff_w|total_difference_coeff_w|scope',gcdcmp),
('r7_family_audit','dim|h|k|S_upper|T_Q134|N6_upper|dedup_needed_coarse_cap|dedup_old_coarse_cap|Q197_cold_already_charged|Q197_hot_already_charged|optional_syntax_negation_cost|scope',r7fam),
('first_differences','ordinal|item|prior|recomputed|disposition',diffs),
('dom7_local_replay','rank|input_parameter_bits|need_gcd|A_bits|x_bits|u_bits|gcd_calls|sum_calls|sum_terms|peak_partial_bits|bound|status',replay),
('summary','item|value', [('A total',268),('S2A audited',40),('remaining A',228),('S1 manifest members',sum(1 for v in vr if v[0]=='S1 member')),('extra members',5),('source and count bindings (all A)',268),('old domain polynomials',len(slots)),('disjoint domcost slices',len(alloc)),('dedup slots',len(ded)),('closure cost rows',len(cr)),('local domain replays',len(replay)),('local domain gcd calls',sum(r[6] for r in replay)),('local domain sums',sum(r[7] for r in replay)),('local domain dot terms',sum(r[8] for r in replay)),('full CL7 replay',0)]+sorted(counts.items()))]:tab(name,cols,data)
print('S2A 40/268; 228 remain; old domain coefficients 10/10; dedup 12/12; closure 70/70; local domain 48/48; TEST only')
