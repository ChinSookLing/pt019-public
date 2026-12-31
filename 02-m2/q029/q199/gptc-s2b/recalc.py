#!/usr/bin/env python3
"""Q199 S2B, W6 arithmetic slot self-audit. Offline, standard library only.
Usage: python3 -I -S -B recalc.py [result-directory]
No frozen file writes. All new mathematical bounds are TEST/conditional.
"""
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO,StringIO
from fractions import Fraction as F
from collections import Counter,defaultdict
from types import SimpleNamespace
import ast,csv,dis,hashlib,math,re,sys,tempfile
ROOT=Path(__file__).resolve().parent; IN=ROOT/'inputs'; OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'result'; OUT.mkdir(parents=True,exist_ok=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
def rows(b):return list(csv.DictReader(StringIO(b.decode()),delimiter='\t'))
def tab(n,head,rs):
 with (OUT/(n+'.tsv')).open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head.split('|'));w.writerows(rs)
def mf(b):return {p.removeprefix('*').removeprefix('./'):h for h,p in (l.split(maxsplit=1) for l in b.decode().splitlines())}
verified=[]
def reader(z,prefix,label):
 assert z.testzip() is None
 def rd(p):return z.read(prefix+p.removeprefix('./'))
 for p,h in mf(rd('SHA256SUMS')).items():
  assert sha(rd(p))==h,(label,p);verified.append((label,p,h,'MATCH'))
 return rd
p=IN/'PT019-Q199-GPT-C-S2A.zip';assert sha(p.read_bytes())=='a2bc39c1ea17d04122425224533cb85247f2bc90988f5d5169cbdfd552fb75a3'
ra=reader(ZipFile(p),'PT019-Q199-GPT-C-S2A/','S2A')
s1b=ra('inputs/PT019-Q199-GPT-C-S1.zip');assert sha(s1b)=='2b2b1fa1070decf5e1ae2acfc08383fabaefbf6d7ad352f71c997ed9b73494b5'
r1=reader(ZipFile(BytesIO(s1b)),'PT019-Q199-GPT-C-S1/','S1')
qb=r1('inputs/PT019-Q199-PACK.zip');assert sha(qb)=='9d75e04ab2569b7b09de4496e66c4bc88ee64ae7fa31e0bd942815bb66b67856';qz=ZipFile(BytesIO(qb));assert qz.testzip() is None
p=IN/'PT019-Q166-GPT-C-CP05.zip';assert sha(p.read_bytes())=='93c6f8eb625c208894473de352c5061d6e73daa9435c6f66c749703073ddad1e'
r5=reader(ZipFile(p),'PT019-Q166-GPT-C-CP05/','Q166 CP05')
for x in rows((IN/'provenance.tsv').read_bytes()):
 h=sha((IN/x['copy']).read_bytes()); assert h==x['member_sha']==mf((IN/x['manifest']).read_bytes())[x['manifest_path']];verified.append(('selected '+x['archive'],x['member'],h,'MATCH to supplied manifest; not full parent recheck'))
err=(IN/'PT019-Q204-ERRATA.md').read_bytes();assert sha(err)=='655e796c2a946a2fb095ed6cddec45b039b0c39f4a4a41ae63a91550a0104e00'
verified.append(('Q204','PT019-Q204-ERRATA.md',sha(err),'received byte pin; A00 original not separately provided'))
ref=lambda p:rows(r1('inputs/ref/'+p));local=lambda p:rows((IN/p).read_bytes())
Aall={int(x['ordinal']):x for x in rows(qz.read('q194/gap_classification.tsv')) if x['category']=='a'};assert len(Aall)==268
prev={int(x['ordinal']) for x in rows(ra('result/audit_40.tsv'))};remain={int(x['ordinal']) for x in rows(ra('result/remaining_A228.tsv'))};assert len(prev)==40 and len(remain)==228 and not prev&remain and prev|remain==set(Aall)
sel={i:x for i,x in Aall.items() if i in remain and (x['file_line'].startswith('cl7bind.py:') or (x['file_line'].startswith('g2cl7.py:') and x['function'] in ('w6','nrm')))};assert len(sel)==55
assert Counter((x['file_line'].split(':')[0],x['function']) for x in sel.values())=={('cl7bind.py','w6_time'):21,('cl7bind.py','a49_w6'):6,('cl7bind.py','nrm'):4,('g2cl7.py','w6'):20,('g2cl7.py','nrm'):4}
site={x['site_id']:x for x in ref('PT019-Q190-A06-CP2/g6_sites.tsv')};obs=Counter();by=defaultdict(Counter)
for x in ref('PT019-Q190-A06-CP2/g6_counts.tsv'):
 obs[x['site_id']]+=int(x['executions']);by[(x['category'],x['seed'])][x['site_id']]+=int(x['executions'])
src={n:r1('inputs/src/'+n) for n in ('cl7bind.py','g2cl7.py')}
for n,b in src.items():assert b==r5('inputs/src/cl7/'+n);verified.append(('cross archive source',n,sha(b),'MATCH'))
for i,x in sel.items():
 n=x['file_line'].split(':')[0];b=src[n];assert sha(b)==x['version_sha256'];assert site[x['site_id']]['source_expr']==x['source_expr'];assert obs[x['site_id']]==int(x['observed_executions'])
 l,c,ll,cc=map(int,re.search(r':(\d+):(\d+)-(\d+):(\d+):\d+$',x['site_id']).groups());ls=b.decode().splitlines();assert l==ll and ls[l-1][c:cc]==x['source_expr'],i
# Symbolic positive polynomials, variable w=bit_length(max abs raw W6 v).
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
  r=P(1)
  for _ in range(n):r=r*self
  return r
 def coeff(self):return self.c+(0,)*(5-len(self.c))
 def s(self):return ','.join(map(str,self.coeff()))
 def at(self,w):return sum(c*w**i for i,c in enumerate(self.c))
 def ge0(self):return all(c>=0 for c in self.c)
 def text(self,var='w'):return '+'.join(str(c)+(f'*{var}^{i}' if i>1 else '*'+var if i else '') for i,c in enumerate(self.c) if c) or '0'
w=P([0,1]);A=lambda h:h+1;M=lambda h,k:(h+1)*(k+1);G=lambda h:(2*h+1)*(h+1)**2;Glegacy=lambda h:(2*h+3)*(h+1)**2
Phi=lambda h:32*h**3+116*h**2+148*h+64
Fslot=lambda h:4*Glegacy(2*h+3)+12*M(2*h+3,2*h+3)+12*A(2*h+3)
def parse(s):return P([int(x) for x in s.split(',')])
# Normalize table order: these ten slots are DISJOINT by source phase, not by AST node count.
labels=['raw gcd','raw divisions','normalization controls','S2 domain gcd','S2 domain controls','S2 integer M','S2 integer A','scale product','scale Fraction','original closed nrm']
legacy=rows(r5('a49_cost.tsv'));planes=local('q173cp03_primitive_cost.tsv');adapter=rows(r5('w6_adapters.tsv'))
branches=['finite','rank4','rank3-Z14','middle-babai','rank3','rank2','rank1','plane-middle','plane-low']
slotrows=[];summ=[];oldpolys={};newpolys={};slots={};widthrows=[]
for entry in ('w6','certify'):
 for e in branches:
  plane=e.startswith('plane-');s=P(8) if e=='finite' else w+2;t=P(10) if e=='finite' else s+(34 if e=='plane-middle' else 58) if plane else 2*s+7
  # s<=w+2 via padding; finite s<=8 and t<=10; no inference from R7 table guard.
  H=s+t+3 if not plane else s+t+w+4
  z=t+w+1 if not plane else t+w+2
  ndiv=5 if entry=='w6' else 10
  old=[5*Glegacy(w),ndiv*M(w,w),150*A(w+3),5*Glegacy(s),24*A(s+1),25*M(H,H),15*A(H),M(z,z),Fslot(z) if not plane else Phi(z),42*Fslot(t+2*w+10) if not plane else 42*Phi(t+2*w+12)]
  # Q173 CP03's plane G price also uses Glegacy; frozen coefficients tested below.
  if not plane:
   actual=[(i,r) for i,r in enumerate(legacy,2) if r['entry']==entry and r['exit']==e];loc='Q166 CP05 a49_cost.tsv'
  else:
   component=e+'_'+('W6_r_ge3' if entry=='w6' else 'W6_rank2');actual=[(i,r) for i,r in enumerate(planes,2) if r['component']==component][-10:];loc='Q173 CP03 primitive_cost.tsv'
  assert len(actual)==10,(entry,e,len(actual))
  for j,((i,r),p0) in enumerate(zip(actual,old)):
   assert parse(r['coeff_c0_to_c4']).coeff()==P(p0.c if isinstance(p0,P) else p0).coeff(),(entry,e,j,i,r['coeff_c0_to_c4'],p0.text() if isinstance(p0,P) else p0)
  # Same abstract Q159 school model, not a CPython C-level operation bound. Leave set/sort implementation separate.
  # Controls: reserve 100A(w+3) including <=25 sort comparisons CONDITIONAL on fixed-size comparison model;
  # actual concrete sort/hash protocol cost separately OPEN. Domain controls 11 numeric + 5 fixed type tests <=16.
  q=t+w+1
  new=[5*G(w),ndiv*M(w,w),100*A(w+3),5*G(s),16*A(s+1),5*(2*M(t,s)+2*M(t+s,t)+M(t,3)),5*(2*A(t)+A(t+3)),M(t,w),Phi(q),42*Phi(q)]
  # If s=8 fixed and w small, width comparisons are still coefficientwise valid using w>=0 and s bound.
  for j,((i,r),p0,p1) in enumerate(zip(actual,old,new)):
   d=p0-p1;assert d.ge0(),(entry,e,j,d.s());slotrows.append((entry,e,j+1,labels[j],loc,i,r.get('unit',r.get('operation')),p0.s(),p1.s(),d.s(),'conditional arithmetic slot covers; no deduction or transfer of unused allowance'))
   slots.setdefault((entry,j+1),[]).append(f'{e}:{i}')
  tot=sum(old,P(0));newtot=sum(new,P(0));assert (tot-newtot).ge0();oldpolys[entry,e]=tot;newpolys[entry,e]=newtot
  if not plane:
   ad=next(r for r in adapter if r['entry']==entry and r['exit']==e)
   # old textual polynomial reproduced from independent sum; parse positive monomials.
   def textpoly(s):
    z=[0]*5
    for term in s.split('+'):
     m=re.fullmatch(r'(\d+)(?:\*b(?:\^(\d+))?)?',term);assert m,term
     z[int(m.group(2) or (1 if '*b' in term else 0))]+=int(m.group(1))
    return tuple(z)
   assert textpoly(ad['new_outer_cost'])==tot.coeff()
  summ.append((entry,e,s.text(),t.text(),q.text(),tot.s(),newtot.s(),(tot-newtot).s(),'MATCH; keep old coefficients, not a new net increment'))
  widthrows.append((entry,e,s.text(),t.text(),(t+w).text(),(t+w).text(),q.text(),(2*q+1).text(),'g divides v, v/g integer; uniform stored q+margin; generic raw product <=2q+1, no Q204 tight TR imported'))
# Source level occurrence caps. nrm from g2cl7 has two disjoint callers.
hi=(3,2,1,0,0);lo=(1,1,1,1,1);both=tuple(a+b for a,b in zip(hi,lo))
vc=lambda v,k:','.join(str(x*k) for x in v)
# tuple = old slot id, local count, operand widths, raw, reduced, condition, scope
# Old slots include all related arithmetic, not just selected A sites.
meta={
 33:(10,1,'q+1','2q+3','q','nrm(x) from rank2 original six','L'),34:(10,1,'q','q+1','q+1','floor exact division','L'),35:(10,1,'q+1','2q+3','q','two Fraction values; exact compare only','L'),36:(10,1,'q+1','2q+3','q','1-x after reduction','L'),
 39:(5,1,'s','s+1','bool','len=5 and integer types','B'),40:(5,4,'s','s+1','bool','strict ascending','B'),41:(5,4,'3','4','3','k in 0..3','B'),42:(4,1,'s','s','s','one call, <=5 binary folds, not 5 external calls','B'),43:(5,1,'s','s+1','bool','domain gcd == 1','B'),56:(0,0,'literal','none','1','index -1 constant; no dynamic negation; MAXIN comparison separate history-dependent','B'),
 59:(3,6,'w','w+1','bool','six original nonzero values; early reject only lowers visits','L'),64:(3,6,'w','w','w','six original |v|','L'),72:(1,5,'w','w','w','m<=5 distinct; gcd fold initial zero','L'),73:(2,5,'w','w','w','m quotients','L'),78:(3,1,'3','4','bool','post sort pad log branch test; arithmetic reserve','L'),80:(2,5,'w','w','w','only if m=5 (L87 short-circuit); repeated 5 exact divisions','L'),83:(3,1,'w','w+1','bool','g>1 test; counter/format residual','L'),
 226:(10,1,'q+1 or H+1','2q+3 or 2H+3','q or H','W6 and after-W6 nrm separate owners','H2'),227:(10,1,'q or H','q+1 or H+1','q+1 or H+1','floor exact division; both callers','H2'),228:(10,1,'q+1 or H+1','2q+3 or 2H+3','q or H','min compares two Fractions; both callers','H2'),229:(10,1,'q+1 or H+1','2q+3 or 2H+3','q or H','complement after floor; both callers','H2'),
 231:(3,6,'w','w','w','six abs original','H'),232:(3,1,'w','w+1','bool','nonempty S, positive min','H'),234:(1,5,'w','w','w','m<=5 gcd folds','H'),235:(2,5,'w','w','w','m quotients','H'),237:(3,5,'max(w,3)','max(w,3)+1','bool','<=5 membership tests, <=5 element comparisons per test','H'),238:(3,5,'3','4','3','c=1..5, final c<=6','H')}
for base,scope in [(87,'L'),(241,'H')]:
 # normalized checks order is identical in both wrappers
 for j,m in enumerate([(6,5,'t,3','t+3','t+3','outer times 6'),(7,5,'t+3','t+4','bool','outer >=D'),(7,5,'t','t+1','t','min of residue/complement; one compare'),(6,5,'t,s','t+s','t+s','first a*x'),(6,5,'t+s,t','t+s','t','first mod'),(7,5,'t','t+1','t','D-residue'),(6,5,'t,s','t+s','t+s','second a*x'),(6,5,'t+s,t','t+s','t','second mod')]):meta[base+j]=(*m,scope)
 for j,m in enumerate([(9,1,'t+w','2(t+w)+1','t+w','F(a,D*g) normalized once'),(8,1,'t,w','t+w','t+w','D*g'),(0,6,'q','see helper','<=t','call boundary; child nrm charged once'),(10,6,'q+1,3','2q+3','bool','closed >=1/6'),(10,6,'t+w,w','2q+1','t+w','t*v=a*(v/g)/D; signed exact'),(10,6,'3','7','3','F(1,6) constructor')]):meta[base+8+j]=(*m,scope)
assert set(meta)==set(sel),(set(meta)-set(sel),set(sel)-set(meta))
audit=[]
for i,x in sorted(sel.items()):
 j,n,op,raw,store,cond,scope=meta[i];cap=vc(lo,n) if scope=='L' and x['function']!='nrm' else vc(lo,6*n) if scope=='L' else vc(hi,n) if scope=='H' else vc(hi,12*n) if scope=='H2' else vc(both,1 if i==56 else n)
 # For 56 syntax occurrence 1 per call; dynamic arithmetic count 0.
 if i==56:cap=vc(both,1)
 ent=['certify'] if scope=='L' else ['w6'] if scope in ('H','H2') else ['w6','certify']
 loc='; '.join(en+': '+','.join(slots[en,j]) for en in ent) if j else ('no integer operation; separate historical MAXIN residual' if i==56 else 'nrm helper body; no additional charge at call edge')
 if scope=='H2':loc+='; Q173 theta/rho safety after W6 (separate 24 helper primitive slots per high rank)'
 status='OLD_SLOT_CONDITIONAL' if j else 'LITERAL_MODEL_RESIDUAL' if i==56 else 'EDGE_CONDITIONAL'
 units='0 (call edge or literal)' if not j else 'at most 5 binary gcd folds' if i==42 else 'at most 5 integer element comparisons' if i==237 else '1 logical arithmetic operation (expand F/G by model)'
 audit.append((i,x['site_id'],x['file_line'],x['function'],x['source_expr'],x['primitive'],x['caller'],x['dim_rank'],x['execution_condition'],cap,n,op,raw,store,cond,j,loc,status,obs[x['site_id']],x['observed_operand_bits'],x['observed_internal_bits'],x['observed_result_bits'],'TEST/conditional; original classification retained; author self-check',units))
# observed shared-helper reconciliation by seed/group, not a new replay.
byrows=[]
for (cat,seed),counts in sorted(by.items()):
 c=lambda i:counts[sel[i]['site_id']]
 h=c(251);l=c(97)
 if h or l:
  assert all(c(i)==2*h for i in (226,227,228,229));assert all(c(i)==l for i in (33,34,35,36));assert h%6==l%6==0
  byrows.append((cat,seed,h//6,l//6,h,l,2*h,c(226),'PASS; observed helper calls split W6 versus post-centre; not global proof'))
# Cross-check family/layer substitution against actual Q173 component and selector rows.
height=[x for x in local('q173_height_substitutions.tsv') if x['N']=='7'];route=local('q173_route_components.tsv');sub=local('q173_selector_substitutions.tsv');family=[];centre=[];layercaps=[]
for x in height:
 d,r,a,W,V=map(int,[x['dim_L'],x['rank'],x['A_bits'],x['W_bits'],x['V_bits']]);en='certify' if r==2 else 'w6';si='rank2' if r==2 else f'r{r}';lg=(r-1).bit_length()
 assert int(x['D_bits'])==2*V+65
 H=a+W+2*V+65+lg+12
 old=(r+1+6*(2*r+16))*Phi(4*H)+100*A(H)
 match=[(i,y) for i,y in enumerate(route,2) if y['N']=='7' and int(y['dim_L'])==d and y['rank']==str(r) and y['component']=='theta/rho safety after W6'];assert len(match)==1
 i,y=match[0];assert parse(y['exact_coeff_c0_to_c4']).coeff()==P(old).coeff()
 if r>=3:
  helper=24*Phi(4*H);assert old>=helper;centre.append((d,r,a,W,V,H,i,old,24,helper,old-helper,'helper from g2cl7:77 only; rest of safety slot reserved, not audited in S2B'))
 ss=[z for z in sub if z['N']=='7' and int(z['dim_L'])==d and z['site']==si];assert len(ss)==9
 cap=[(i,y) for i,y in enumerate(route,2) if y['N']=='7' and int(y['dim_L'])==d and y['rank']==str(r) and y['component']=='W6 nine-exit coefficient max'];assert len(cap)==1
 i,y=cap[0];pmax=tuple(max(parse(z['coeff_c0_to_c4']).coeff()[j] for z in ss) for j in range(5));assert parse(y['exact_coeff_c0_to_c4']).coeff()==pmax
 for e in branches:
  z=next(z for z in ss if z['exit']==e);v0=oldpolys[en,e].at(V);v1=newpolys[en,e].at(V);full=parse(z['coeff_c0_to_c4']).coeff();assert full[0]>=v0>=v1
  if e.startswith('plane-'):
   m=next(x for x in local('q173cp03_mixed_plane_composition.tsv') if x['branch']==e and x['site']==('W6_rank2' if en=='certify' else 'W6_r_ge3'));fullsrc=parse(m['complete_coeff'])
  else:fullsrc=parse(next(x['total_coeff_c0_to_c4'] for x in adapter if x['entry']==en and x['exit']==e))
  assert full==(fullsrc.at(V),0,0,0,0),(d,r,e)
  family.append((d,r,en,e,a,W,V,v0,v1,v0-v1,full[0],i,'local W6 wrapper old budget covers; no coefficient subtraction; pre-threshold height not Q193 table height'))
 layercaps.append((d,r,en,V,i,9,'MATCH old W6 nine-exit coefficient maximum'))
assert len(height)==11 and len(family)==99 and len(centre)==6
# Q204 amendments: independent arithmetic only, retain A00 reported proof/status limits.
old410=220*Phi(1365)+A(3);new410=220*Phi(105)+A(3);assert (old410,new410)==(17952440920484,8434470884)
errrows=[('E1','dom7.rank storage 7a+7; TR limited to cross-reduction; 5a+7 counterexample','Q204 L7 and user A00 report','not imported into W6; generic 2beta+1 raw bound; no counterexample rerun','reported signed scope, no new proof'),('E2','319 rank5 k parameter','Q204 L8','no table k bound at high rank','numeric OPEN'),('E3','410 dim5 independent rank slot','Q204 L9',f'{old410} -> {new410}; control <=20A(3)={20*A(3)} separate; old slot retained','TEST candidate; do not change P7'),('E4','407 sort','Q204 L10','295240 enumeration retained; comparator implementation OPEN; W6 small-sort model also conditional','OPEN'),('E5','290/436 atan2','Q204 L11','original domain GAP; not tested in W6 replay','OPEN')]
# Explicit runtime leftovers, including non-A siblings that share arithmetic reserves.
res=[('norm','set/hash/sort/list/index/object','cl7bind:73-88 / g2cl7:36-43','150A(w+3) legacy abstract control envelope; 100A(w+3) candidate includes <=25 sort comparisons under conditional fixed comparison algorithm','concrete sort, hash, equality dispatch, memory and index cost OPEN'),('domain','type/list/tuple/iterator','cl7bind:62-66','24A(s+1) legacy reserve; 16A(s+1) candidate numeric and fixed type checks','object/runtime OPEN'),('history','CNT/MAXIN/REC','cl7bind:65,67-69,75,78-79,87-88','arithmetic CNT increments with historical width; MAXIN max compares current s and historical width','do not use current w alone; string conversion/logging/runtime OPEN'),('core','CL.a49_select','cl7bind:66','CP04 selector/core+loader retained, two S2 certificates in core/loader plus one outer certificate','loader C binding and A49 path proof remain prior conditions'),('shared','g2cl7:nrm at L77','g2cl7:75-77','24 helper slots in independent theta/rho safety','remaining dot/UMN rows to audit later'),('scope','illegal input','w6_time/g2cl7.w6','only six nonzero values, <=5 distinct absolute, nonempty, asserted success','empty input not legal; do not claim total API fail-closed beyond specified guards')]
# Conservative successful-call counts for all wrapper normalization controls (including non-A siblings).
# Sort comparisons are separate from concrete implementation: allocate the old fixed-pairwise model only.
controls=[('six raw abs',6,6,'one per original value'),('six zero tests',0,6,'rank2 only'),('positivity/length/nonempty',3,1,'one positivity and length/nonempty in high; one len>5 low'),('padding loop condition',6,6,'<=5 visits + failed guard'),('padding membership integer equality',25,25,'<=5 tests each comparing <=5 entries'),('padding increment',5,5,'c<=6'),('post-padding checks and list comparison',0,6,'rank2: len(S)<5 + at most five equality checks; repeated // in separate slot'),('g>1 test',0,1,'rank2 logging predicate'),('two sort comparison allowance',25,25,'conditional fixed pairwise comparison model; not pinned Timsort bound'),('set equality allowance',15,15,'conditional pairwise model for <=6 inputs; hash/runtime separate')]
assert sum(x[1] for x in controls)<=100 and sum(x[2] for x in controls)<=100
callcaps=[(d,hi[d-1],lo[d-1],both[d-1],6*hi[d-1],6*hi[d-1],6*lo[d-1],12*hi[d-1],5*both[d-1],1 if d>=4 else 0,'all high ranks fail -> visit all; rank2 may be skipped on earlier ZR success') for d in range(1,6)]
diffs=[('D1','g2cl7.nrm:31, original Q194 shared helper','one generic helper owner','two callers: 6 per high W6 + 6 per post-centre safety; separate Q173 slots','8 frozen groups reconciled; 372=186+186'),('D2','cl7bind:87, station 80','diagnostic residual','repeat // exactly five only if initial distinct m=5; already 10 raw division slot','no extra arithmetic increment; log counter remains'),('D3','cl7bind:68, station 56','unary negative syntax','constant -1 in local bytecode; MAXIN comparison is a separate historical site','do not charge dynamic negation; no runtime closure'),('D4','cl7bind:64, station 42','one gcd(*S2) site','one external call, <=5 abstract binary folds (<=4 nontrivial)','no multiplication by 5 of the outer site count'),('D5','W6 scale and product widths','legacy t+2w+10/12 for generic Fraction slots','g|v gives reduced product bitlen<=t0+w; generic operand beta=t0+w+1','not a CPython-specific TR assertion; keep legacy coefficients'),('D6','Q204 E3 / Q199-S1 station 410',str(old410),str(new410),'dim5 only; old rough comparison retained; control 80 separate; candidate not yet applied')]
# Deterministic local replay: exact frozen adapter functions extracted without executing module imports.
# Direct frozen selector (not full loader/dispatch); the supplied module sources stay immutable.
replays=[];reject=[];literal=[]
def extract(n,names,env):
 tree=ast.parse(src[n].decode(),filename=n);tree.body=[v for v in tree.body if isinstance(v,ast.FunctionDef) and v.name in names];assert len(tree.body)==len(names);exec(compile(tree,n,'exec'),env);return env
with tempfile.TemporaryDirectory() as td:
 path=Path(td)
 for n in ('selector.py','lattice.py','poly45.py','finite.json'):(path/n).write_bytes(r5('inputs/a49/'+n))
 # Frozen module pins are verified via CP05 manifest; no loader emulation claimed.
 sys.path.insert(0,td);import selector
 class DomainError(Exception):pass
 class Adapter:
  def __init__(self):self.calls=[]
  def a49_select(self,u):
   s=selector.select(u);self.calls.append((u,s));return s
 for en in ('w6','certify'):
  for j,base in enumerate([(1,1,1,1,1,1),(2,2,3,3,3,2),(2,3,5,7,7,7),(1,2,3,4,5,5),(111,166,238,277,336,111),(69,102,104,183,254,104)]):
   for sc in (1,2**16+1,2**127+1,2**511+1):
    vals=tuple(v*sc*(-1 if i%2 else 1) for i,v in enumerate(base));cnt=Counter();obj=Adapter()
    def gcd(*args):cnt['gcd_'+str(len(args))]+=1;return math.gcd(*args)
    env=extract('cl7bind.py',{'nrm','a49_w6','w6_time'},{'math':SimpleNamespace(gcd=gcd,floor=math.floor),'F':F,'CNT':Counter(),'REC':[],'MAXIN':defaultdict(int),'A49Domain':DomainError,'CL':obj})
    ge=extract('g2cl7.py',{'nrm','w6'},{'gcd':gcd,'floor':math.floor,'F':F,'CLB':SimpleNamespace(a49_w6=env['a49_w6'])})
    ee=ge if en=='w6' else env;nn=ee['nrm']
    def spy(z):cnt['nrm']+=1;return nn(z)
    ee['nrm']=spy
    t=ge['w6'](vals) if en=='w6' else env['w6_time'](vals,'certify');assert len(obj.calls)==1
    u,cert=obj.calls[0];m=len(set(map(abs,vals)));g=math.gcd(*vals);normal=sorted({abs(v)//g for v in vals});c=1
    while len(normal)<5:
     if c not in normal:normal.append(c)
     c+=1
    normal.sort();assert tuple(normal)==u and t==cert.time/g and cnt['nrm']==6 and cnt['gcd_2']==m and cnt['gcd_5']==1 and c<=6
    assert all(min((t*v)%1,1-(t*v)%1)>=F(1,6) for v in vals)
    wv=max(abs(v).bit_length() for v in vals);cv=g.bit_length();s0=max(v.bit_length() for v in u);t0=max(cert.time.numerator.bit_length(),cert.time.denominator.bit_length());q0=max(t.numerator.bit_length(),t.denominator.bit_length());pmax=max(max(abs((t*v).numerator).bit_length(),(t*v).denominator.bit_length()) for v in vals)
    assert s0<=max(wv-cv+1,3) and s0<=wv+2 and q0<=t0+cv and pmax<=t0+wv and q0<=2*wv+65
    es=cert.branch;tb=10 if es=='finite' else s0+(34 if es=='plane-middle' else 58) if es.startswith('plane-') else 2*s0+7;assert t0<=tb
    replays.append((en,j,sc.bit_length(),','.join(map(str,vals)),wv,cv,m,c-1,','.join(map(str,u)),s0,es,str(cert.time),t0,str(t),q0,pmax,cnt['gcd_2'],cnt['gcd_5'],cnt['nrm'],'PASS local direct selector; not loader/whole chain'))
  # reject only documented invalid classes, no empty-input extension
  for vals in ((0,1,2,3,4,4),(1,2,3,4,5,6)):
   obj=Adapter();env=extract('cl7bind.py',{'nrm','a49_w6','w6_time'},{'math':math,'F':F,'CNT':Counter(),'REC':[],'MAXIN':defaultdict(int),'A49Domain':DomainError,'CL':obj});ge=extract('g2cl7.py',{'nrm','w6'},{'gcd':math.gcd,'floor':math.floor,'F':F,'CLB':SimpleNamespace(a49_w6=env['a49_w6'])})
   try: (ge['w6'](vals) if en=='w6' else env['w6_time'](vals,'certify'))
   except (DomainError,AssertionError) as ex:assert not obj.calls;reject.append((en,str(vals),type(ex).__name__,0,'PASS expected local reject'))
   else:raise AssertionError('invalid input unexpectedly accepted')
 # Verify literal -1 compile behavior within exact function. No actual integer negative operation billed.
 instructions=list(dis.get_instructions(env['a49_w6']));negative=[i for i in instructions if i.opname=='LOAD_CONST' and i.argval==-1]
 assert negative and not any(i.opname=='UNARY_NEGATIVE' for i in instructions)
 literal=[(56,'cl7bind.py:68','LOAD_CONST -1',len(negative),'no UNARY_NEGATIVE in function',sys.version.split()[0],'TEST local interpreter; historical MAXIN still OPEN')]
 sys.path.pop(0)
# cumulative checkpoint integrity
newremain=remain-set(sel);assert len(newremain)==173 and not prev&set(sel) and len(prev|set(sel))==95
remrows=[(i,Aall[i]['site_id'],Aall[i]['file_line'],Aall[i]['function'],Aall[i]['primitive'],Aall[i]['source_expr'],'NEXT_CHECKPOINT') for i in sorted(newremain)]
assert len(replays)==48 and len(reject)==4
# Output deterministic, all new tables in result/ only.
tab('normalization_controls','unit|high_max|rank2_max|basis',controls)
tab('call_caps','dim|high_W6|rank2_W6|total_W6|high_original_nrm|high_centre_nrm|rank2_original_nrm|high_nrm_total|domain_gcd_folds_cap|direct_rank2_entry|scope',callcaps)
tab('first_differences','id|location|before|after|disposition',diffs)
tab('input_verification','origin|member|sha256|state',verified)
tab('audit_55','ordinal|site_id|file_line|function|expression|primitive|caller|dim_rank|original_condition|max_site_visits_d1_d5|site_visits_per_wrapper_or_helper|operand_bits|raw_temp_bits|stored_bits|derived_condition|slot_id|old_slot_locator|disposition|observed_executions|observed_operand_bits|observed_internal_bits|observed_result_bits|evidence|arithmetic_units_per_site_visit',audit)
tab('slot_coverage','entry|exit|slot|name|old_table|old_row|old_unit|old_coeff_c0_to_c4|new_coeff_c0_to_c4|nonnegative_slack_coeff|status',slotrows)
tab('wrapper_polynomials','entry|exit|s_bits|t0_bits|q_beta|old_outer_coeff|new_outer_coeff|slack_coeff|status',summ)
tab('width_propagation','entry|exit|s_bits|t0_bits|scaled_t_bits|reduced_product_bits|Phi_operand_beta|raw_temp_generic|basis',widthrows)
tab('family_substitution','dim|rank|entry|exit|A_bits|W_bits|V_bits|old_wrapper_cost|candidate_wrapper_cost|slack|Q173_full_exit_c0|Q173_route_row|status',family)
tab('family_route_check','dim|rank|entry|V_bits|Q173_route_row|exit_count|status',layercaps)
tab('shared_nrm_centre','dim|rank|A_bits|W_bits|V_bits|H|Q173_route_row|old_total|helper_fraction_slots|helper_budget|unallocated_balance|status',centre)
tab('observed_caller_split','category|seed|high_W6_calls|rank2_W6_calls|high_original_nrm|rank2_original_nrm|expected_high_all_nrm|actual_high_all_nrm|status',byrows)
tab('replay','entry|base_id|scale_bits|raw_values|w|g_bits|distinct|padding_iterations|normalized_S2|s|branch|t0|t0_bits|t|scaled_bits|reduced_product_bits|gcd_binary_calls|gcd_multi_calls|nrm_calls|status',replays)
tab('reject','entry|raw_values|error|selector_calls|status',reject)
tab('literal_bytecode','ordinal|location|opcode|count|check|python|state',literal)
tab('q204_errata','id|item|source|application|state',errrows)
tab('open_runtime','item|kind|location|arithmetic_scope|open',res)
tab('remaining_A173','ordinal|site_id|file_line|function|primitive|expression|status',remrows)
tab('summary','item|value',[('A original',268),('S2A audited',40),('S2B audited',55),('cumulative audited',95),('remaining',173),('input verification records',len(verified)),('slot checks',len(slotrows)),('wrapper polynomials',len(summ)),('family substitutions',len(family)),('family route checks',len(layercaps)),('shared nrm centre slots',len(centre)),('observed nrm caller split groups',len(byrows)),('local direct selector replays',len(replays)),('local rejects',len(reject)),('full CL7 dispatch replays',0),('observed original high W6 calls',sum(z[2] for z in byrows)),('observed rank2 W6 calls',sum(z[3] for z in byrows)),*[(f'replay branch {e}',n) for e,n in sorted(Counter(z[10] for z in replays).items())],*sorted(Counter(z[17] for z in audit).items())])
print('PASS',len(audit),'sites',len(slotrows),'slot comparisons',len(family),'family substitutions',len(replays),'local replays',len(reject),'rejects; no full chain')
