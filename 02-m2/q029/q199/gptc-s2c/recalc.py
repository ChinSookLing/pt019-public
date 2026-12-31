#!/usr/bin/env python3
"""Q199 S2C: threefcl7/d4cl7 only. Standard library, offline. TEST only.
python3 -I -S -B recalc.py [output-directory]
Reads pinned zip bytes; local function replays, not a dispatch rerun.
"""
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO,StringIO
from collections import Counter,defaultdict
from fractions import Fraction as F
from types import SimpleNamespace
import ast,csv,hashlib,math,itertools,json,re,sys,inspect,dis,tempfile
ROOT=Path(__file__).resolve().parent; IN=ROOT/'inputs'; OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'result';OUT.mkdir(parents=True,exist_ok=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
def rows(b):return list(csv.DictReader(StringIO(b.decode()),delimiter='\t'))
def tab(n,head,data):
 with (OUT/(n+'.tsv')).open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head.split('|'));w.writerows(data)
verified=[]
def reader(data,prefix,label,manifest=True):
 z=ZipFile(BytesIO(data));assert z.testzip() is None
 def rd(p):return z.read(prefix+p.removeprefix('./'))
 if manifest:
  for line in rd('SHA256SUMS').decode().splitlines():
   h,p=line.split(maxsplit=1);p=p.removeprefix('*').removeprefix('./');assert sha(rd(p))==h,(label,p);verified.append((label,p,h,'MATCH'))
 return rd
p=IN/'PT019-Q199-GPT-C-S2B.zip';assert sha(p.read_bytes())=='95c17aa53279bf10f20faf6093278b00ed7d61a2d7789e98b7a4409125d17c8d'
rb=reader(p.read_bytes(),'PT019-Q199-GPT-C-S2B/','S2B')
ra=reader(rb('inputs/PT019-Q199-GPT-C-S2A.zip'),'PT019-Q199-GPT-C-S2A/','S2A')
r1=reader(ra('inputs/PT019-Q199-GPT-C-S1.zip'),'PT019-Q199-GPT-C-S1/','S1')
r5=reader(rb('inputs/PT019-Q166-GPT-C-CP05.zip'),'PT019-Q166-GPT-C-CP05/','Q166 CP05')
q=reader(r1('inputs/PT019-Q199-PACK.zip'),'','Q199 pack',False)
assert sha((IN/'PT019-Q190-A06-CP2.zip').read_bytes())=='c284c6e8337912f0d3a3b0ca8a84160d36a1d0853364cdf5af5f940527a3818a'
c2=reader((IN/'PT019-Q190-A06-CP2.zip').read_bytes(),'','Q190 CP2')
for f,expected in [('PT019-Q201-A00.md','8245932143d234260120aec0b0b95293f3bf339ac68c133892449b1a98f5319d'),('PT019-Q205-A05.md','682f732369ab4c04b24912d500faff5ff081f666ce8fca7f73beac87c4110c80')]:
 b=(IN/f).read_bytes();assert sha(b)==expected;verified.append(('received bytes, no separate origin manifest',f,expected,'MATCH to receipt'))
ref=lambda p:rows(r1('inputs/ref/'+p)); Aall={int(r['ordinal']):r for r in rows(q('q194/gap_classification.tsv')) if r['category']=='a'}
assert len(Aall)==268
prev={int(r['ordinal']) for r in rows(ra('result/audit_40.tsv'))}|{int(r['ordinal']) for r in rows(rb('result/audit_55.tsv'))}
remain={int(r['ordinal']) for r in rows(rb('result/remaining_A173.tsv'))};assert len(prev)==95 and len(remain)==173 and prev|remain==set(Aall) and not prev&remain
selected={i:r for i,r in Aall.items() if i in remain and r['file_line'].split(':')[0] in ('threefcl7.py','d4cl7.py')};assert len(selected)==96
assert Counter(r['file_line'].split(':')[0] for r in selected.values())=={'threefcl7.py':55,'d4cl7.py':41}
# Q190 original order is NOT Q194 ordinal order. Join stable site_id only.
sites={r['site_id']:r for r in rows(c2('input/g6_sites.tsv'))};obs=Counter();obs_grp=defaultdict(Counter)
for r in rows(c2('result/g6_counts.tsv')):obs[r['site_id']]+=int(r['executions']);obs_grp[r['site_id']][r['category']]+=int(r['executions'])
src={n:c2('input/src/cl7chain_v4/'+n) for n in ('threefcl7.py','d4cl7.py','g2cl7.py','dispatch7.py','dom7.py','cl7bind.py','plane7.py')}
for n,b in src.items():assert sha(b)==sha(r1('inputs/src/'+n)),n
# Source text exact AST span, source pins, and recorded counts (not new dynamics).
recon=[]
for i,r in sorted(selected.items()):
 n=r['file_line'].split(':')[0];s=sites[r['site_id']]; assert sha(src[n])==r['version_sha256']==s['version_sha256'];assert s['source_expr']==r['source_expr']
 m=re.search(r':(\d+):(\d+)-(\d+):(\d+):\d+$',r['site_id']); l,c,ll,cc=map(int,m.groups()); lines=src[n].decode().splitlines(); span='\n'.join([lines[l-1][c:]]+lines[l:ll-1]+[lines[ll-1][:cc]]) if l!=ll else lines[l-1][c:cc];assert span==r['source_expr'],(i,span)
 assert obs[r['site_id']]==int(r['observed_executions']);recon.append((i,r['site_id'],r['file_line'],obs[r['site_id']],json.dumps(dict(sorted(obs_grp[r['site_id']].items())),sort_keys=True),'MATCH'))
# Parse draft cells, not its superseded running totals.
draft={}
for ln in (IN/'PT019-Q205-A05.md').read_text().splitlines():
 if re.match(r'^\d+ \| (threefcl7|d4cl7)\.py:',ln):
  x=ln.split(' | ');i=int(x[0]);assert i not in draft and len(x)==9,(i,len(x));draft[i]=x[1:]
assert set(draft)==set(selected)
assert Counter(x[1] for x in draft.values())=={'OLD_SLOT_CONDITIONAL':85,'EDGE_CONDITIONAL':9,'DIAGNOSTIC_RESIDUAL':1,'LITERAL_MODEL_RESIDUAL':1}
# Exact coefficient arithmetic, b is Q173 log2(max u) envelope; w=b+1.
class P:
 def __init__(self,v=0):
  if isinstance(v,P):self.c=v.c
  elif isinstance(v,(list,tuple)):self.c=tuple(F(x) for x in v)
  else:self.c=(F(v),)
 def __add__(self,v):
  v=P(v);return P([self.atc(i)+v.atc(i) for i in range(max(len(self.c),len(v.c)))])
 __radd__=__add__
 def __neg__(self):return P([-v for v in self.c])
 def __sub__(self,v):return self+-P(v)
 def __rsub__(self,v):return P(v)+-self
 def __mul__(self,v):
  v=P(v);r=[F(0)]*(len(self.c)+len(v.c)-1)
  for i,x in enumerate(self.c):
   for j,y in enumerate(v.c):r[i+j]+=x*y
  return P(r)
 __rmul__=__mul__
 def __pow__(self,n):
  r=P(1)
  for _ in range(n):r=r*self
  return r
 def atc(self,i):return self.c[i] if i<len(self.c) else F(0)
 def coeff(self):assert all(v==0 for v in self.c[5:]);return tuple(self.atc(i) for i in range(5))
 def s(self):return ','.join(map(str,self.coeff()))
 def ge0(self):return all(x>=0 for x in self.c)
 def at(self,b):return sum(x*b**i for i,x in enumerate(self.c))
def px(s):return P([F(x) for x in s.split(',')])
def affine(s):
 if re.fullmatch(r'\d+',s):return P(int(s))
 t=re.fullmatch(r'(\d+)\*b\^0 \+ (\d+)\*b\^1',s);assert t,s;return P([int(t[1]),int(t[2])])
def mx(*xs):return P([max(P(x).atc(i) for x in xs) for i in range(5)])
A=lambda h:P(h)+1;M=lambda h,k:(P(h)+1)*(P(k)+1);G=lambda h:(2*P(h)+1)*(P(h)+1)**2;Phi=lambda h:32*P(h)**3+116*P(h)**2+148*P(h)+64
b=P([0,1]);w=b+1
lg=lambda x:(x-1).bit_length()
def rankcost(n,r,h,solve=False):
 cols=r+int(solve);piv=min(n,r);width=4**piv*h+(4**piv-1)//3;slots=2*n*cols+n*piv+piv*(n-1)*(1+2*cols)
 if solve:width=2*width+2;slots+=4*r
 return slots*Phi(width)
def dots(n,r,a,x):return n*r*(M(a,x)+A(a+x+lg(r)+2))+n*A(a+x+lg(r)+2)
def domcost(n,r,a,x,w):return n*G(w)+r*G(x)+dots(n,r,a,x)+rankcost(n,r,a)+100*A(a+x+w+10)
def closed(n,h,wb,repeat=1):
 H=h+wb+6;return repeat*(n*(5*M(H,H)+5*A(H))+4*A(H))
def invcost(s):
 h=4*s+16;return (2*s+3)*(4*M(h,h)+8*A(h))+4*M(h,h)+8*A(h)
route=ref('PT019-Q173-GPT-C/route_components.tsv');height=ref('PT019-Q173-GPT-C/height_substitutions.tsv');oldlr=ref('PT019-Q173-GPT-C/lr2_widths.tsv');closure=ref('PT019-Q194-GPT-C-S3/closure_primitives.tsv')
height2={int(r['dim_L']):r for r in height if r['N']=='7' and r['rank']=='2'}
def rloc(d,comp):
 rr=[(i,r) for i,r in enumerate(route,2) if r['N']=='7' and r['dim_L']==str(d) and r['component']==comp and (comp!='theta/rho safety after W6' or r['rank']=='2')];assert len(rr)==1,(d,comp);return rr[0][0],px(rr[0][1]['exact_coeff_c0_to_c4'])
def loc(comp):return 'Q173 route_components.tsv rows '+','.join(str(rloc(d,comp)[0]) for d in range(1,6))+' '+comp
LRC=loc('LR2-SQ formula and integer closure');CENT=loc('theta/rho safety after W6');K1='Q173 row '+str(rloc(5,'K1 and dispatch domain')[0])+' extra K1 pools only (not S2A domcost slices)';COORD='Q173 row '+str(rloc(5,'readout solve or HNF 2x2')[0])+' / CP02 entry_cost 2x2';GUARD=loc('rank2 domain and threshold')+' separate 100*A(x+a+32)';LOAD='Q167 one-time load; explicit new one-time arithmetic subledger, no per-dispatch addition';R7='Q194 S3 closure_primitives.tsv / group_costs.tsv; Q177 CP02/03, Q193 table only';EDGE='CALL_EDGE_CONDITIONAL';OLD='OLD_SLOT_CONDITIONAL';RES='RESERVE_CONDITIONAL';LIT='LITERAL_MODEL_RESIDUAL';ONE='ONE_TIME_ARITHMETIC';meta={}
def put(i,scope,cap,ar,op,store,raw,slot,disposition,note):
 assert i in selected and i not in meta,i
 meta[i]=(scope,cap,ar,op,store,raw,slot,disposition,note)
# T=certify reached (<=1/dispatch), R=table, J=LR2-SQ; T=R+J on success.
for i,ar,op,st in [(392,'1 integer mul','3,5','7'),(393,'1 integer add','7,10','10'),(394,'1 integer add','10,9','10'),(395,'1 square','3','5'),(396,'1 square','5','10'),(397,'1 square','5','9'),(398,'1 integer comparison','10,10','bool')]:
 put(i,'LOAD','1/import',ar,op,st,op,LOAD,ONE,'assert at 398 executes under __debug__; exact constants, no runtime binding')
for i,ar,op,st,raw in [(401,'6 gcd folds','w,w','<=w','<=w (abstract Euclid)'),(402,'1 sum macro / 6 integer adds','2w+3','2w+3','2w+3'),(403,'1 compare','2w+3,50','bool','2w+3 or 50'),(404,'6 squares','w','2w','2w'),(405,'6 floor divisions','w,w','w','w'),(406,'1 fixed exponent 5 / <=4 abstract mul','10','50','50')]:
 put(i,'dim5 reduce12','(0,0,0,0,1)'+(' x6' if i in (401,404,405) else ''),ar,op,st,raw,K1,RES,'sum charges additions only; nested // and ** separate; full u width retained before K1')
for i,ar,op,st in [(414,'<=15 mul','a,a','2a'),(415,'<=15 sub','2a','2a+1'),(416,'<=15 mul','a,a','2a')]:put(i,'dim5 first nonzero determinant','(0,0,0,0,15)',ar,op,st,st,COORD,OLD,'D=0 test companion 413/etc by source; break on first nonzero; a=20 signed HNF cap')
for i in range(417,425):
 ctor=i in (417,421);sub=i in (419,423);ar='1 Fraction constructor (not division)' if ctor else '1 integer sub' if sub else '1 integer mul';op='w+a+1,2a+1' if ctor else 'w+a' if sub else 'w,a';st='max(w+a+1,2a+1)' if ctor else 'w+a+1' if sub else 'w+a'
 put(i,'dim5 only first nonzero pair','(0,0,0,0,1)',ar,op,st,'constructor normalization <= max(w+a+1,2a+1) (abstract gcd); no float' if ctor else st,COORD,OLD,'L42 runs once, never 15 times; numerator children charged once; x_pre<=w+a+1')
for i,ar in [(429,'1 list equality / <=6 integer comparisons'),(430,'6 integer mul'),(431,'6 integer add'),(432,'6 integer mul')]:
 put(i,'dim5 Ax recheck (before DOM.check_Ax)','(0,0,0,0,'+('1)' if i==429 else '6)'),ar,'a,k_pre' if i in (430,432) else 'a+k_pre+1,w','bool' if i==429 else 'a+k_pre+1' if i==431 else 'a+k_pre','a+k_pre+1',COORD,OLD,'k_pre=w+a+1; list equality runtime separate; L44 not the separate DOM L45 check')
# Centre widths, numerator/denominator maximum; H is the old Q173 uniform envelope.
# T0=D0+W+1, V0=a+T0, Q0=2V0+1, rho bits<=a+7, Bc=4H.
for i in (438,439):put(i,'rank2 centre','T','1 mixed Fraction mul','D0,W','T0','<=D0+W+1',CENT,OLD,'D0=2V+65 inherited; no R7 certificate substitution')
for i,ar,op,st,cap in [(440,'1 max macro / 5 int comparisons','a+1','a+1','T'),(441,'6 abs','a','a','6T'),(442,'6 add','a','a+1','6T'),(443,'6 abs','a','a','6T'),(444,'1 Fraction construction','1,a+7','a+7','T'),(445,'1 integer mul','6,a+1','a+7','T'),(446,'6 Fraction mul','a+7,a+1','a+7 (exact rho*row sum <=1/42)','6T'),(447,'6 Fraction comparisons','a+7,Q0+4','bool','6T'),(448,'6 abs','a','a','6T'),(449,'6 add','a','a+1','6T'),(450,'6 abs','a','a','6T'),(452,'6 Fraction sub','Q0,3','Q0+4','6T'),(453,'6 Fraction mul','a,T0','V0','6T'),(454,'6 Fraction add','V0,V0','Q0','6T'),(455,'6 Fraction mul','a,T0','V0','6T'),(456,'6 Fraction constructions','1,3','3','6T')]:
 put(i,'rank2 centre safety (assert-enabled)',cap,ar,op,st,'<=2*Bc+1 for Fraction; integer result width as listed',CENT,OLD,'old uniform Bc=4H, H=a+W+D0+13; L, rho not 21/27-bit universally')
put(451,'rank2 centre','6T','6 helper calls (callee charged in centre budget)','Q0','<=Q0','callee rows 103-106',CENT,EDGE,'one call per row; no additional full Phi for call edge')
for i,ar,op,st in [(457,'1 abs','k_pre','k_pre'),(458,'1 add','k_pre','k_pre+1'),(459,'1 compare','k_pre+1,a+6','bool'),(460,'1 abs','k_pre','k_pre'),(461,'1 mul','5,a+1','a+6')]:put(i,'rank2 pre-threshold (both endpoints)','T',ar,op,st,st,GUARD,RES,'x before branch, k_pre=w+offset; do not use Q193 table k for LR2 guard')
# d4.nrm exact Fraction floor and proper fractional part.
for i,ar,op,st in [(103,'1 Fraction subtraction','Q0,Q0+1','<=Q0'),(104,'1 exact integer floor division','Q0,Q0','<=Q0+1'),(105,'1 Fraction comparison, return selected operand','Q0,Q0','<=Q0'),(106,'1 Fraction subtraction','1,Q0','<=Q0')]:put(i,'nrm only from certify L52','6T',ar,op,st,'<=2*(Q0+1)+1 (generic raw Fraction); floor integer operands <=Q0',CENT,OLD,'numeric floor not float; CPython runtime separate; no double charge 451')
for i,scope,cap,slot,note in [(107,'R7 table all dim1-5','R',R7,'plane7 core separate (both cold and warm); not just dim4/5'),(109,'R7 table all dim1-5','R',R7,'witness L32 adds one d4.ok, separate from plane7 internal check'),(462,'above threshold all dim','J',LRC,'LR2 formula callee charged; edge free only in arithmetic accounting'),(463,'below threshold all dim','R',R7,'witness wraps R7; no second R7 fee'),(464,'both rank2 successful exits','T',R7+' / '+LRC,'certify L57 also LR2; shared check once per endpoint; use endpoint certificate width')]:put(i,scope,cap,'1 call boundary','callee','callee','callee',slot,EDGE,note)
for i,ar in [(110,'1 bool subtraction'),(111,'1 integer compare'),(112,'1 integer compare')]:put(i,'sgn called twice per LR2','2J',ar,'1 (bool)' if i==110 else 'k_pre','<=1 bit' if i==110 else 'bool','same',LRC,OLD,'sgn() call edges 129/132 do not bill body again')
# LR2-specific reduced operand/storage width (the signed fraction numerator OR denominator).
lrmap={113:('1 abs','k_pre','k_pre'),114:('1 int add','k_pre','L1'),115:('1 abs','k_pre','k_pre'),116:('1 Fraction mul','k_pre,theta','theta+k_pre'),117:('1 Fraction sub','theta+k_pre','f0'),118:('1 Fraction mul','k_pre,theta','theta+k_pre'),119:('1 exact ceil / 1 int div + 2 neg','lo/hi','ceil k'),120:('1 Fraction sub','f0,rhoL1','lo/hi'),121:('1 Fraction mul','rho,L1','rhoL1'),122:('1 Fraction compare','ceil k,lo/hi','bool'),123:('1 Fraction add','f0,rhoL1','lo/hi'),124:('1 Fraction mul','rho,L1','rhoL1'),125:('1 Fraction div','ceil k+f0+1,L1','tau'),126:('1 Fraction sub','ceil k,f0','ceil k+f0+1'),127:('1 Fraction add','theta,tau+1','theta prime'),128:('1 Fraction mul','tau,1','tau+1'),129:('1 call sgn','k_pre','1'),130:('1 Fraction sub','theta,tau+1','theta prime'),131:('1 Fraction mul','tau,1','tau+1'),132:('1 call sgn','k_pre','1'),133:('1 integer compare','k_pre','bool'),134:('1 abs','k_pre','k_pre'),135:('1 integer compare','k_pre','bool'),136:('1 integer modulo','raw k*inverse,k_pre','k_pre'),137:('1 integer mul','ceil k,k_pre','raw k*inverse'),138:('1 integer neg','ceil k','ceil k'),140:('1 integer modulo','k_pre,k_pre','k_pre'),141:('constant literal -1 (no dynamic negation)','1','1'),142:('1 Fraction div','theta prime+k_pre+1,k_pre','t before mod'),143:('1 Fraction add','theta prime,k_pre','theta prime+k_pre+1'),145:('1 Fraction sub','t before mod,t before mod+1','<=t before mod (proper fraction)'),146:('1 exact integer floor division','t before mod','t before mod+1')}
for i,(ar,op,st) in lrmap.items():
 cap='J (s!=0 and |s|>1)' if i in (136,137,138,140,141) else 'J (s!=0)' if i in (134,135,142,143) else 'J'
 disp=EDGE if i in (129,132) else LIT if i==141 else OLD
 note='old LR2 formula width table; generic raw width <=2*beta+1 for Fraction binary; C inverse/allocator still OPEN'
 if i==142:note+='; s=0 uses separate non-A station 144 (L48), not 142'
 if i==136:note+='; only outer modulo here, inverse is 139 and product 137'
 if i in (119,146):note+='; exact Fraction __ceil__/__floor__ integer division, not float'
 put(i,'LR2-SQ prethreshold x width',cap,ar,op,st,'<=2*beta_LR2+1 (generic raw arithmetic; no TR claim)',LRC,disp,note)
assert set(meta)==set(selected),(set(selected)-set(meta),set(meta)-set(selected))
# Detailed slot budgets; verify old coefficients exactly and allocate only once.
budget=[];prim=[];widths=[];lrv=[]
def price(group,d,loc,n,width,unit,cost):
 prim.append((group,d,loc,n,width,unit,P(cost).s()));return P(cost)
def addbudget(d,group,row,old,new,note):
 diff=old-new;assert diff.ge0(),(d,group,old.s(),new.s(),diff.s());budget.append((d,group,row,old.s(),new.s(),diff.s(),'MATCH_CONDITIONAL',note))
# one-time costs independent of per-dispatch coefficients
loadcost=3*M(5,5)+M(3,5)+2*A(10)+A(10)
price('one-time module K1NORM',0,'threefcl7:24-25',7,'<=10','3 M(5,5)+M(3,5)+3 A(10)',loadcost)
# Q201 independently check exact rank4 candidate, keep original S1 budget untouched.
old410=220*Phi(1365)+A(3);new410=220*Phi(105)+A(3);assert old410.at(0)==17952440920484 and new410.at(0)==8434470884
# K1: reconstruct aggregate Q173 row and separate actual K1 from prior domcost allocation and control reserve.
a=20;kpre=w+21
qrow,qold=rloc(5,'K1 and dispatch domain');pool=12*G(w)+100*M(2*w+100,2*w+100)+200*A(2*w+100)
assert (pool+3*domcost(6,2,20,kpre,w)).coeff()==qold.coeff()
k1=price('K1',5,'threefcl7:32',6,'w','G(w)',6*G(w))+price('K1',5,'threefcl7:33 quotients+squares',12,'w','M(w,w)',12*M(w,w))+price('K1',5,'threefcl7:33 sum',6,'2w+3','A(2w+3)',6*A(2*w+3))+price('K1',5,'threefcl7:33 fixed power',4,'50','M(50,50)',4*M(50,50))+price('K1',5,'threefcl7:33 compare',1,'2w+53','A(2w+53)',A(2*w+53))
# S2A dispatch branch reserve <=24; only provisional reserve, do not free residual balance.
addbudget(5,'K1 + S2A dispatch controls',qrow,pool,k1+24,'3 domcost slices reserved separately; other controls/key/log not presumed covered')
# Cramer and explicit Ax check. Companions D truth test, denominator comparison, int extraction included once.
row,old=rloc(5,'readout solve or HNF 2x2');assert old.coeff()==(rankcost(6,2,a+w,True)+dots(6,2,a,kpre)).coeff()
cb=price('R12 coordinates',5,'L40 D products',30,'20,20','M(20,20)',30*M(20,20))+price('R12 coordinates',5,'L40-41 sub and truth',30,'41','A(41)',30*A(41))+price('R12 coordinates',5,'L42 numerator products',4,'w,20','M(w,20)',4*M(w,20))+price('R12 coordinates',5,'L42 numerator subtraction',2,'w+21','A(w+21)',2*A(w+21))+price('R12 coordinates',5,'L42 F constructors',2,'w+42','Phi(w+42) conservative construction',2*Phi(w+42))+price('R12 coordinates',5,'L43 denominator compares and int extraction',4,'w+42','A(w+42), exact integer conversion abstract',4*A(w+42))+price('R12 coordinates',5,'L44 Ax product/add/equality',24,'w+42','12 M(20,w+21)+12 A(w+42)',12*M(20,kpre)+12*A(20+kpre+1))
addbudget(5,'R12 coordinate readout',row,old,cb,'not DOM L45, not rank410 or key_L; no reuse of these budgets')
for d,hh in sorted(height2.items()):
 a=int(hh['A_bits']);W=int(hh['W_bits']);V=int(hh['V_bits']);D=int(hh['D_bits']);x=affine(hh['x_bits']);assert D==2*V+65,(d,hh)
 # x_bits column is b+offset+1 in Q173; explicit source upper bound unchanged.
 H=a+W+D+13;Bc=4*H;T0=D+W+1;V0=a+T0;Q0=2*V0+1;assert Bc>=Q0+4
 widths.append((d,a,W,V,D,x.s(),T0,V0,Q0,a+7,Bc,'old conditional Q173 heights; Q193 k only R7 table'))
 row,old=rloc(d,'theta/rho safety after W6');assert old.coeff()==(123*Phi(Bc)+100*A(H)).coeff()
 cc=price('centre',d,'L50 theta',2,Bc,'Phi',2*Phi(Bc))+price('centre',d,'L51 row norms and max',23,H,'A',23*A(H))+price('centre',d,'L51 rho product',1,'6,a+1','M',M(6,a+1))+price('centre',d,'L51 F(1,42L)',1,Bc,'Phi',Phi(Bc))+price('centre',d,'L52 row norm repeated',18,H,'A',18*A(H))+price('centre',d,'L52 rho product + dot + rhs + compare + F(1,7)',42,Bc,'Phi (7 per row)',42*Phi(Bc))+price('centre',d,'d4.nrm L22 two sub + min',18,Bc,'Phi (3 per row)',18*Phi(Bc))+price('centre',d,'d4.nrm exact floor',6,Bc,'M',6*M(Bc,Bc))
 addbudget(d,'rank2 centre including nrm',row,old,cc,'63 Phi, 6 exact div, 41 A, one M; S2B high-rank nrm is different slot')
 row,old=rloc(d,'rank2 domain and threshold');reserve=100*A(x+a+32);assert old.coeff()==(3*domcost(6,2,a,x,w)+reserve).coeff()
 guard=price('guard',d,'L53 two abs + add + compare',4,'x+a+7','A',4*A(x+a+7))+price('guard',d,'21*L',1,'5,a+1','M',M(5,a+1));addbudget(d,'rank2 pre-threshold control reserve',row,reserve,guard,'outside 3 domcost slices; logging not included')
 # Reproduce each Q173 LR2 stored width and old cost. No table k substitution.
 rho=a+9;theta=P(T0);L1=x+1;f0=2*(theta+x)+1;q0=rho+L1;lo=f0+q0+1;kk=lo+1;tau=kk+f0+1+L1;th=theta+tau+2;thcheck=2*(th+x)+1;rawm=kk+x+2;tpre=th+2*x+2;tpost=2*tpre+2;integ=tpost+x+th+2;beta=mx(theta,rho,L1,f0,q0,lo,kk,tau,th,thcheck,rawm,tpre,tpost,integ)+4
 for name,v in [('theta',theta),('rho',rho),('L1',L1),('f0',f0),('rhoL1',q0),('lo/hi',lo),('ceil k',kk),('tau',tau),('theta prime',th),('theta check',thcheck),('raw k*inverse',rawm),('t before mod',tpre),('t after mod',tpost),('final integrality check',integ),('uniform operand width',beta)]:
  rr=[z for z in oldlr if z['N']=='7' and z['dim_L']==str(d) and z['quantity']==name];assert len(rr)==1 and affine(rr[0]['bits_upper']).coeff()==P(v).coeff(),(d,name);lrv.append((d,name,P(v).s(),rr[0]['bits_upper'],'MATCH; reduced bound, not tight implementation TR'))
 row,old=rloc(d,'LR2-SQ formula and integer closure');oldformula=64*Phi(beta)+G(x+1)+invcost(x+1)+32*M(beta,beta)+64*A(beta);oldclosure=closed(6,beta,w,5);assert old.coeff()==(oldformula+oldclosure).coeff()
 # One worst nonzero branch; reserve one extra Phi for s=0 companion instead of relying on mutual exclusion.
 form=price('LR2 formula',d,'L43-49 Fraction arithmetic incl compare and L48 companion',18,beta.s(),'Phi',18*Phi(beta))+price('LR2 formula',d,'L43 ceil/L49 floor and L46 mod,mul,mod',5,beta.s(),'M',5*M(beta,beta))+price('LR2 formula',d,'L41,43-46 bool/int/abs/neg incl ceil negations',15,beta.s(),'A',15*A(beta))+price('LR2 formula',d,'L46 site139 modular inverse',1,(x+1).s(),'INV (same abstract EGCD as Q173)',invcost(x+1))
 # Full LR2 endpoint closure: certify and dispatch (+g2 chain for dims1-3); minsafe uses 2 products,2 mod,sub,min per row and 5 outer min+final compare.
 n=3 if d<=3 else 2;Q=beta+w+6;mincheck=24*M(Q,Q)+6*M(Q,Q)+5*A(Q)+6*2*A(Q)+A(Q)+M(3,Q)+A(Q) # intentionally overbound 7*min / comparisons
 # 6*(2mul+2mod)=24 M, +6M spare for scale; 5+12+2 adds compare. <= one old closure group.
 check=closed(6,beta,w,n)+mincheck
 assert (oldclosure-check).ge0()
 addbudget(d,'LR2 formula',row,oldformula,form,'includes 139 INV, 144 else companion; floor/ceil exact integer ops; no C-level signoff')
 addbudget(d,'LR2 shared closed check and minsafe',row,oldclosure,check,'n='+str(n)+' actual ok calls; no R7 check reuse; S2A final dispatch accounting retained, not newly added')
# R7 shared/witness closure recompute exact old costs by owner; not charge again.
clrows=[]
for d in range(1,6):
 for loc0 in ['plane7.py:150','d4cl7.py:23,32','threefcl7.py:57','g2cl7.py:118','dispatch7.py:55','dispatch7.py:28,56-57']:
  rr=[z for z in closure if int(z['dim'])==d and z['source']==loc0];assert rr
  total=0
  for z in rr:
   a0=int(z['operand_1_bits']);c0=int(z['operand_2_bits']);kind=z['kind'];unit=int(z['cost_unit']);price0=(a0+1)*(c0+1) if kind=='M' else max(a0,c0)+1
   assert price0==unit,(z,price0);cost=unit*int(z['local_count'])*int(z['site_calls']);assert cost==int(z['charged_cost']);total+=cost
  clrows.append((d,loc0,rr[0]['site_calls'],len(rr),total,rr[0]['owner'],'MATCH old Q194; separate owner; no new fee'))
# Q201 counterexample independently reproduce the 277-bit raw product, not a CPython actual path assertion.
card=(IN/'PT019-Q201-A00.md').read_text();matrix=[ast.literal_eval('['+','.join(re.findall(r'-?\d+',ln))+']') for ln in card.splitlines() if re.match(r'^\[\s*-?\d',ln)]
assert len(matrix)==6 and all(len(x)==4 for x in matrix)
m=[[F(x) for x in row] for row in matrix];r=0;rawcase=[]
for c in range(4):
 p=next((i for i in range(r,len(m)) if m[i][c]!=0),None)
 if p is None:continue
 m[r],m[p]=m[p],m[r]
 for i in range(len(m)):
  if i==r or not m[i][c]:continue
  f=m[i][c]/m[r][c]
  if r==3 and i==1:
   x=m[i][3];y=f*m[r][3];assert x==y
   b1=abs(x.numerator*y.denominator).bit_length();b2=abs(y.numerator*x.denominator).bit_length();assert b1==b2==277
   rawcase.append((32,r+1,i,3,str(x),str(y),b1,b2,264,'old hypothetical multiply-before-reduce counterexample; NOT current interpreter trace'))
  m[i]=[a0-f*b0 for a0,b0 in zip(m[i],m[r])]
 r+=1
assert len(rawcase)==1
# Freeze signed scope; exact local version hash for floor/ceil only, no blanket TR binding.
fracpath=Path(inspect.getfile(F)); fracsha=sha(fracpath.read_bytes()); envrow=[(sys.version.split()[0],fracsha,inspect.getsource(F.__floor__).strip().replace('\n',' '),inspect.getsource(F.__ceil__).strip().replace('\n',' '),'Q201 TR signed only 3.12.16 and 3.13.18 bound implementation; local 3.13.5 uses Route A/generic widths')]
# Frozen local function replay. Import only standalone plane7 and A49 from pinned bytes; use actual wrappers via exact AST nodes.
def extract(data,names,env):
 tr=ast.parse(data); nodes=[n for n in tr.body if isinstance(n,(ast.FunctionDef,ast.ClassDef)) and n.name in names];assert {n.name for n in nodes}==set(names);exec(compile(ast.Module(body=nodes,type_ignores=[]),'<frozen-function>','exec'),env);return env
replays=[];r12=[];floorchecks=[];reject=[]
with tempfile.TemporaryDirectory() as td:
 path=Path(td)
 for n in ('selector.py','lattice.py','poly45.py','finite.json'):(path/n).write_bytes(r5('inputs/a49/'+n))
 sys.path.insert(0,td);import selector
 plane={'__name__':'plane7_local'};exec(compile(src['plane7.py'],'plane7.py','exec'),plane);P7=SimpleNamespace(**plane)
 de=extract(src['d4cl7.py'],{'nrm','ok','R7NoClosedTime','witness','sgn','lr2sq'},{'F':F,'floor':math.floor,'ceil':math.ceil,'P7':P7});D4=SimpleNamespace(**de)
 DOM=SimpleNamespace(**extract(src['dom7.py'],{'DomainError7','_c','_isint','rank','check_u','check_Ax'},{'F':F,'gcd':math.gcd,'CNT':{}}))
 UM=SimpleNamespace(**extract(c2('input/frozen/umn.py'),{'det','construct'},{'math':math,'F':F}))
 class Adapter:
  def a49_select(self,u):return selector.select(u)
 be=extract(src['cl7bind.py'],{'A49Domain','nrm','a49_w6','w6_time'},{'F':F,'math':math,'CNT':Counter(),'REC':[],'MAXIN':defaultdict(int),'CL':Adapter()});CLB=SimpleNamespace(**be)
 # Direct certify on frozen logged A/x; no g7.dispatch or g2 routing rerun.
 te=extract(src['threefcl7.py'],{'certify'},{'DOM':DOM,'umn':UM,'CLB':CLB,'d4':D4,'F':F});certify=te['certify']
 for d in (4,5):
  for j,z in enumerate(rows(c2('input/dir%d.tsv'%d)),1):
   if z['status']!='ok':continue
   log=z['log'];ma=re.search(r"A'?=(\[.*?\]) x'?=(\([^)]*\)) -> rank 2:",log);assert ma,log;AA=ast.literal_eval(ma[1]);xx=ast.literal_eval(ma[2]);uu=ast.literal_eval(z['u']);assert [a0*xx[0]+b0*xx[1] for a0,b0 in AA]==uu
   res=certify(uu,AA,xx);assert res[:3]==(z['how'],int(z['a']),int(z['D'])),(d,j,res,z['how'],z['a'],z['D']);assert de['ok'](uu,res[1],res[2]);replays.append((d,j,str(uu),str(AA),str(xx),res[0],res[1],res[2],res[3],str(abs(xx[0])+abs(xx[1])>21*res[3]),'MATCH frozen logged endpoint; local direct selector, not loader/dispatch'))
 # Actual R12 with frozen g7 functions, but use module pinned tfn_sr path only for lift generation; execute local exact functions in temp files.
 fr=path/'frozen';fr.mkdir();(fr/'src').mkdir()
 for n in ('g7.py','src/tfn_sr.py'):(fr/n).write_bytes(c2('input/frozen/'+n))
 # Avoid g7 import side effects; extract only functions and constants from frozen AST; in_V/lifts use globals from source.
 g7data=c2('input/frozen/g7.py');g7ast=ast.parse(g7data)
 # g7.lifts depends on BOX, HI, HN, N, H etc. use actual module import in temp copy after its pinned import tfn_sr is available.
 sys.path.insert(0,str(fr/'src'));sys.path.insert(0,str(fr));import g7
 tenv=extract(src['threefcl7.py'],{'reduce12'},{'DOM':DOM,'g7':g7,'gcd':math.gcd,'F':F,'itertools':itertools,'K1NORM':954,'R12DROP':4,'R12CALLS':[]})
 for rr in [z for z in replays if z[0]==5][:3]:
  uu=ast.literal_eval(rr[2]);AA=ast.literal_eval(rr[3]);xx=ast.literal_eval(rr[4]);lv=g7.lifts(uu);assert g7.rank(list(lv))==5
  ans=tenv['reduce12'](uu,lv);assert ans[0]==AA and ans[1]==xx,(ans,AA,xx);r12.append((rr[1],str(uu),len(lv),str(ans[0]),str(ans[1]),str(ans[2]),'MATCH frozen R12; fixed one deletion, no dispatch'))
 # Separate signed exact helper tests; local nrm and floor/ceil not float.
 for h in (1,8,64,256,1024):
  for n in (-(2**h-1),-1,0,1,2**h-1):
   for d0 in (1,2**h+1):
    z=F(n,d0);f=math.floor(z);c=math.ceil(z);r=de['nrm'](z);assert f<=z<f+1 and c-1<z<=c and r==min(z%1,1-z%1);assert max(abs(r.numerator).bit_length(),r.denominator.bit_length())<=max(abs(z.numerator).bit_length(),z.denominator.bit_length());floorchecks.append((h,str(z),f,c,str(r),'PASS exact floor/ceil+nrm'))
 # Local LR2 branch coverage including s=0, |s|=1 and s negative; use mathematical interval contract, not chain reachability.
 # theta rational arbitrary and rho fixed, 2*rho*(|s|+|p|)>1, primitive x; ensure line integrality and mod output.
 lrtests=[]
 for h in (5,64,256,1024):
  n=2**h+1
  for s,p in ((0,1),(1,n),(-1,n),(n,1),(-n,1),(n,n-1)):
   rho=F(1,2) if s==0 else F(1,42);th=(F(-2,7),F(5,11));assert math.gcd(s,p)==1 and 2*rho*(abs(s)+abs(p))>=1
   t=de['lr2sq'](th,rho,s,p);assert 0<=t<1;dist=lambda z:min(z%1,1-z%1);assert dist(s*t-th[0])<=rho and dist(p*t-th[1])<=rho,(s,p,t)
   lrtests.append((h,str(s),str(p),str(rho),str(t),'s=0' if s==0 else '|s|=1' if abs(s)==1 else 'inverse','PASS direct helper outside strict chain guard (rho=1/2 equality, s=0)' if s==0 else 'PASS local strict interval contract; no chain reachability claim'))
 sys.path.pop(0);sys.path.pop(0);sys.path.pop(0)
# Draft differences at each source, do not equate classification with proof.
diff={
 398:'Module assertion executes once with assertions enabled; move arithmetic compare to one-time ledger, not optional diagnostics.',
 392:'Fixed module constants, not per-dispatch old route coefficient. Separate one-time ledger.',393:'same one-time scope',394:'same one-time scope',395:'same one-time scope',396:'same one-time scope',397:'same one-time scope',
 402:'Parent sum counts only six adds; // and ** separate AST sites (405/404).',406:'Fixed exponent 5 call; abstract <=4 products, 50-bit maximum; no C pow implementation claim.',
 417:'Constructor once after first nonzero D; numerator width w+a+1, denominator 2a+1; not 2a+w.',421:'same once per successful pivot; constructor not division.',429:'one list equality with <=6 integer comparisons; width uses k_pre=w+a+1, not R7 table bound.',
 440:'max is 5 comparisons on completed six rows; child abs/add separate.',444:'rho denominator a+7 across all families; 27 only dim4/5.',445:'42*L width a+7; not universal 27.',446:'rho*(row sum) stored numerator/denominator <=a+7 by same L; generic raw wider.',447:'Fraction comparison uses numerator and denominator width, not just magnitude; lhs/rhs distinct.',452:'rhs nrm minus 1/7 has Q0+4 width, not a+29.',454:'addition width sum of both Fraction operand widths +1, not integer-only max+1.',456:'F(1,7) occurs inside six-row generator (6T, not 1T).',459:'21L uses a+6, x_pre before guard; 26 only dim4/5.',461:'21L uses a+6, not universal 26.',464:'d4.ok called for both LR2 and table; separate certificate widths.',
 103:'Fraction proper remainder storage retains denominator width; floor exact integer division.',104:'math.floor(Fraction) exact __floor__ integer //; numeric cost allocated; C runtime still OPEN.',105:'min result magnitude <=1/2 does not imply 1-bit numerator/denominator.',106:'1-x proper Fraction numerator/denominator <=Q0, not 1 bit.',107:'witness also reached from dims1-3 after C3 descent.',110:'bool subtraction, magnitude <=1; compare children priced separately.',114:'integer L1 width max(s,p)+1 (k_pre+1).',119:'math.ceil(Fraction) exact -(-num//den); one division + two signs, not float.',129:'sgn call edge; body at 110-112 once, no double charge.',132:'same sgn call edge.',136:'site136 is modulo only; 137 product, 139 pow inverse, 140 inner mod; no triple-charge.',138:'negation does not increase absolute bit length.',141:'literal -1 compiled constant, no dynamic unary arithmetic.',142:'s!=0 only; s=0 separate L48 site144 (GAP_UNOBSERVED); primitive x gives |p|=1, cannot meet strict |x|_1>21L for integer L>=1.',146:'math.floor exact division in LR2; separate runtime.'}
for i in (418,419,420,422,423,424):diff[i]='After if D: break block executes once, not <=15; first nonzero determinant scan only L40.'
for i in (430,431,432):diff[i]='Use exact prethreshold Cramer k_pre; Ax integer multiplications/addition. Do not use table k.'
for i in (457,458,460):diff[i]='prethreshold x width; preserve variable k_pre.'
for i in (116,117,118,120,121,122,123,124,125,126,127,128,130,131,137,140,143,145):diff[i]='Use Q173 full numerator/denominator width recurrence (not magnitude-only), per-site operands and raw temp separate.'
audit=[];df=[]
for i,r in sorted(selected.items()):
 dd=draft[i];scope,cap,ar,op,store,raw,slot,disp,note=meta[i]
 audit.append((i,r['site_id'],r['file_line'],r['function'],r['primitive'],r['source_expr'],obs[r['site_id']],dd[1],scope,cap,ar,op,store,raw,slot,disp,note,diff.get(i,'draft ownership acceptable under stated conditions; rederived width/count'), 'TEST/conditional; no net fee subtraction'))
 if i in diff or dd[1]!=disp:df.append((i,r['file_line'],dd[1],disp,dd[2],dd[3],diff.get(i,note)))
remaining=remain-set(selected);assert len(remaining)==77 and all(Aall[i]['file_line'].startswith('g2cl7.py:') for i in remaining)
# Literal -1 at L46 (the function also has a genuine -k, so inspect line/source, not absence of UNARY_NEGATIVE globally).
ins=list(dis.get_instructions(de['lr2sq']));assert any(z.opname=='LOAD_CONST' and z.argval==-1 for z in ins)
q201rows=[('Q201 2 / Q204 E1','7a+7 stored, TR implementation-specific','no local blanket TR; generic arithmetic widths used; 277-bit old-path example reproduced'),('Q201 4 / E2','319 binding/count PROOF; k parameter','not in current 96; no table-k substitution'),('Q201 5 / E3','410 dim5 standalone beta105',str(int(new410.at(0)))+' vs '+str(int(old410.at(0)))+'; 20A(3) controls separate; do not add here'),('Q201 6 / E4','407 sorting comparison GAP','295240 enumeration retained; sort constant OPEN'),('Q201 6 / E5','290/436 angle order GAP','not reviewed; wait T6; local successful UMN replay not proof')]
# Aggregate event reconciliation across frozen groups, not observed maxima as universal bounds.
events=[]; countchecks=[]
for group in sorted({g for r in obs_grp.values() for g in r}):
 def count(i):return obs_grp[selected[i]['site_id']][group]
 T=count(464);R=count(463);J=count(462);K=count(403);L=count(398)
 assert T==R+J,(group,T,R,J)
 events.append((group,L,K,T,R,J,count(104),count(456),count(107),count(109),'recorded group totals; no new dynamic replay'))
 for i in sorted(selected):
  if 392<=i<=398:cap=L
  elif 401<=i<=406:cap=6*K if i in (401,404,405) else K
  elif 414<=i<=416:cap=15*K
  elif 417<=i<=425 or i==429:cap=K
  elif 430<=i<=432:cap=6*K
  elif i in (103,104,105,106):cap=6*T
  elif i in (107,109,463):cap=R
  elif i in (110,111,112):cap=2*J
  elif 113<=i<=146 or i==462:cap=J
  elif i in (441,442,443) or 446<=i<=456:cap=6*T
  else:cap=T
  assert count(i)<=cap,(group,i,count(i),cap)
  countchecks.append((group,i,count(i),cap,'MATCH frozen count vs conditional source event cap'))
# Explicitly retain original site 144 status; companion 139 likewise not reclassified.
allgap={int(z['ordinal']):z for z in rows(q('q194/gap_classification.tsv'))}
assert allgap[144]['category']=='d' and allgap[144]['original_status']=='GAP_UNOBSERVED'
companion=[(139,allgap[139]['file_line'],allgap[139]['original_status'],'old INV abstract model retained; C implementation OPEN; not an A96 site'),(144,allgap[144]['file_line'],allgap[144]['original_status'],'strict LR2 branch plus primitive x: s=0 implies |p|=1, L>=1, threshold impossible. Four direct equality-helper probes outside chain. No status change.'),(410,allgap[410]['file_line'],allgap[410]['original_status'],'Q201 separate dim5 beta105 pending costing; do not allocate in R12 coordinate budget')]
# Outputs
for name,header,data in [
 ('input_verification','origin|member|sha256|status',verified),('observed_reconciliation','ordinal|site_id|file_line|executions|per_category|status',recon),('audit_96','ordinal|site_id|file_line|function|primitive|expression|observed|draft_category|scope|count_cap|primitive_account|operand_bits|stored_bits|raw_bits|old_slot|disposition|condition|draft_correction|status',audit),('draft_differences','ordinal|file_line|draft_category|our_category|draft_count|draft_primitive|difference',df),('slot_coverage','dim|group|q173_row|budget_coeff_b|allocated_coeff_b|unallocated_coeff_b|status|note',budget),('primitive_budget','group|dim|source|count|operand_bits|unit_model|cost_coeff_b',prim),('centre_widths','dim|A_bits|W_bits|V_bits|D0_bits|x_pre_coeff_b|theta_bits|dot_term_bits|dot_sum_bits|rho_bits|old_uniform_beta|scope',widths),('lr2_width_recheck','dim|quantity|recomputed_coeff_b|old_width|status',lrv),('r7_closure_recheck','dim|source|calls|primitive_rows|old_cost|owner|status',clrows),('q201_binding','source|ruling|disposition',q201rows),('q201_TR_counterexample','a|pivot|row|column|left|right|raw_cross1_bits|raw_cross2_bits|rejected_bound|status',rawcase),('local_environment','python|fractions_sha256|floor_source|ceil_source|scope',envrow),('certify_replay','dim|fixture_row|u|A|x|exit|a|D|L|above_threshold|status',replays),('reduce12_replay','fixture_row|u|lift_count|A|x|key|status',r12),('floor_ceil_replay','input_h|rational|floor|ceil|nrm|status',floorchecks),('lr2_local_replay','input_h|s|p|rho|time|branch|status',lrtests),('event_counts','group|load|reduce12|certify|table|LR2|nrm_floor|F_1_7|witness_read|witness_ok|status',events),('event_count_checks','group|ordinal|observed|event_cap|status',countchecks),('companion_scope','ordinal|file_line|original_status|note',companion),('remaining_A77','ordinal|site_id|file_line|function|primitive|expression|status',[(i,Aall[i]['site_id'],Aall[i]['file_line'],Aall[i]['function'],Aall[i]['primitive'],Aall[i]['source_expr'],'NEXT_CHECKPOINT_QWEN') for i in sorted(remaining)])]:tab(name,header,data)
cnt=Counter(m[7] for m in meta.values());tab('summary','item|value',[('A total',268),('previous audited',95),('S2C threefcl7',55),('S2C d4cl7',41),('S2C audited',96),('cumulative audited',191),('remaining g2cl7',77),('draft site exact match',96),('slot budgets',len(budget)),('LR2 width rows',len(lrv)),('R7 closure groups',len(clrows)),('draft correction rows',len(df)),('certify direct endpoint replays',len(replays)),('reduce12 local replays',len(r12)),('floor/ceil tests',len(floorchecks)),('LR2 local tests',len(lrtests)),('full dispatch replays',0),('aggregate event count checks',len(countchecks)),('strict interval LR2 helper tests',sum(z[5]!='s=0' for z in lrtests)),('outside strict guard s=0 helper tests',sum(z[5]=='s=0' for z in lrtests)),('one-time abstract arithmetic cost',int(loadcost.at(0))),('input verification entries',len(verified))]+sorted(cnt.items()))
print('S2C 96/96; cumulative 191/268; remaining 77; TEST only; slot groups',len(budget),'local certify',len(replays),'R12',len(r12))
