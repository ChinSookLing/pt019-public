#!/usr/bin/env python3
"""Q199 S3 only. Offline stdlib, exact integers/Fractions. No full dispatch."""
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO,StringIO
from fractions import Fraction as F
from math import gcd,lcm,ceil,factorial
from collections import Counter
import ast,csv,hashlib,inspect,itertools,json,math,random,sys,tempfile,importlib
ROOT=Path(__file__).resolve().parent; IN=ROOT/'inputs'; OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'result';OUT.mkdir(parents=True,exist_ok=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
checks=[]
def tab(name,header,items):
 with (OUT/(name+'.tsv')).open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header.split('|'));w.writerows(items)
def rows(b):return list(csv.DictReader(StringIO(b.decode()),delimiter='\t'))
def readzip(b,label,prefix='',expected=None):
 if expected:assert sha(b)==expected,(label,sha(b));checks.append(('outer',label,sha(b),'MATCH'))
 z=ZipFile(BytesIO(b));assert z.testzip() is None
 def rd(p):return z.read(prefix+p.removeprefix('./'))
 for ln in rd('SHA256SUMS').decode().splitlines():
  h,p=ln.split(maxsplit=1);p=p.removeprefix('*').removeprefix('./');assert sha(rd(p))==h,(label,p);checks.append((label,p,h,'MATCH'))
 return rd
s2d=readzip((IN/'PT019-Q199-GPT-C-S2D.zip').read_bytes(),'S2D','PT019-Q199-GPT-C-S2D/','8b5b2497bbca6d9b12dbfbd95fd24fbc5a746181cbaf0d40e22c1f821da1d67c')
s2c=readzip(s2d('inputs/PT019-Q199-GPT-C-S2C.zip'),'S2C','PT019-Q199-GPT-C-S2C/','baaf10e0a158c299b848b6d0d777858847e8511c3e55638777e9af97c5eae135')
s2b=readzip(s2c('inputs/PT019-Q199-GPT-C-S2B.zip'),'S2B','PT019-Q199-GPT-C-S2B/')
s2a=readzip(s2b('inputs/PT019-Q199-GPT-C-S2A.zip'),'S2A','PT019-Q199-GPT-C-S2A/')
s1=readzip(s2a('inputs/PT019-Q199-GPT-C-S1.zip'),'S1','PT019-Q199-GPT-C-S1/')
cp2=readzip(s2c('inputs/PT019-Q190-A06-CP2.zip'),'Q190 CP2','','c284c6e8337912f0d3a3b0ca8a84160d36a1d0853364cdf5af5f940527a3818a')
q173=readzip(s2d('inputs/PT019-Q173-GPT-C.zip'),'Q173','PT019-Q173-GPT-C-CP04/','ca58343163c3c83b54c37fcbfa0bfdccf06c3c5d4e396812bef52d50a5461d17')
qcp2=readzip((IN/'PT019-Q173-GPT-C-CP02.zip').read_bytes(),'Q173 CP02','PT019-Q173-GPT-C-CP02/','63e2779153e3ed33d9a9eaf4ae17ac6fb79bc2bb3e10ce0db2ced565eb8407e7')
for name,h,blob in [('Q201 received file','8245932143d234260120aec0b0b95293f3bf339ac68c133892449b1a98f5319d',s2c('inputs/PT019-Q201-A00.md')),('Q206 accepted receipt','1b45b545a273bed9a86c44932a39b8ee581f8e6cc74373d6ebc544a0257de0ba',s2d('inputs/PT019-Q206-A10.md')),('Q208/Q209 local conversation excerpts','4ba40ae55cb2e9fec1f6bc74f63c81c9f8847070d9a98e026300f6b79c6c74cb',(IN/'Q208-Q209-receipt.md').read_bytes())]:
 assert sha(blob)==h;checks.append(('receipt',name,h,'MATCH local received bytes; not origin archive certification'))
for n in ('dom7.py','g2cl7.py','threefcl7.py','dispatch7.py','d4cl7.py'):
 a=cp2('input/src/cl7chain_v4/'+n);assert a==s1('inputs/src/'+n);checks.append(('cross-source',n,sha(a),'MATCH'))
for n in ('family_height_layers.tsv','rank_basis_cost.tsv','entry_cost.tsv'):
 assert qcp2(n)==s1('inputs/ref/PT019-Q173-GPT-C-CP02/'+n);checks.append(('cross-table',n,sha(qcp2(n)),'MATCH'))
assert len(rows(s2d('result/A268_completion.tsv')))==268
assert Counter(x['stage'] for x in rows(s2d('result/A268_completion.tsv')))=={'S2A':40,'S2B':55,'S2C':96,'S2D':77}
tab('input_verification','label|path|sha256|result',checks)
# Exact cost definitions and polynomial arithmetic (c0..c2 only for ZR).
A=lambda h:h+1; M=lambda x,y:(x+1)*(y+1);phi=lambda b:32*b**3+116*b*b+148*b+64
bit=lambda x:abs(x).bit_length()
lg=lambda n:(n-1).bit_length()
S={2:(2,1),3:(3,3),4:(5,4),5:(7,7)}
T={2:(3,1),3:(5,4),4:(8,8),5:(13,12)}
# Q201's actual signed width domain; do not transfer to arbitrary GJ shapes or augmented solves.
old=rows(s1('result/dom7_rank_contract.tsv'));layers={(int(x['dim_L']),int(x['r'])):x for x in rows(qcp2('family_height_layers.tsv')) if x['N']=='7'}
# Reconstruct exact Q173 CP02 LH A maxima, including failed-stage propagation, rather than using a rounded a as an exact magnitude.
alpha=58;U=1;top={}
for d in range(1,5):
 v=alpha*U;U=2*v*3**bit(v)*U;top[d]=U
top[4]=top[5]=954**2
amax={}
for d in range(1,6):
 amax0=top[d];r0=6-d if d<=3 else 2
 for r in range(r0,1,-1):
  amax[d,r]=amax0;z=layers[d,r]
  assert bit(amax0)==int(z['A_bits'])
  assert lg(factorial(r)*amax0**(r-1))==int(z['x_bits_offset_from_b'])
  if r>=3:
   al=r*int(z['failure_C'])*r*amax0
   Ku=2*al*3**bit(al);assert bit(Ku)==int(z['C3_kernel_bits']);amax0=r*amax0*Ku
rankrows=[];rankruntime=[]
for z in old:
 d,j,r,a=map(int,[z['dim'],z['rank_call'],z['r'],z['a']]);q=layers[d,r];assert a==int(q['A_bits']);off=int(q['x_bits_offset_from_b']);assert off==int(z['x_offset_from_w'])
 h=4**r*a+(4**r-1)//3;assert h==int(z['beta'])
 s=S[r][0]*a+S[r][1];t=T[r][0]*a+T[r][1]
 nold=18*r+5*r*(1+2*r);nnew=17*r+5*r*(1+2*r);assert nold==int(z['old_slots']) and nnew==int(z['new_uniform_slots'])
 prev=nold*phi(h);assert prev==int(z['old_uniform_arithmetic_cost'])
 new=nold*phi(t);assert new<=prev
 loc='g2cl7.py:95' if r>2 else ('threefcl7.py:45' if d==5 and j==1 else 'threefcl7.py:49')
 path='high-rank initial, before ZR' if r>2 else 'rank2 before threshold; do not use table-only k or H'
 rankrows.append((d,j,loc,r,a,off,f'B+{off}',s,t,h,2*h+1,t,2*t+1,nold,nnew,prev,new,prev-new,path,'Q201 section 2 PROOF storage, TR only bound implementation; price TEST/conditional; inherited height conditional; no debit/credit applied'))
 rankruntime.append((d,j,r,6*r,nnew,6*r+5*r,r, int(z['fraction_object_results_cap']), 'S1 index/increment candidate; global reservation unallocated','Fraction C/object/branch/list allocation/runtime OPEN'))
# Retain the exact S1 index/increment receipt; do not infer a fresh reservation.
for i,z in enumerate(old):
 rr=list(rankruntime[i]);rr[-2]=f"S1 index/increment cost candidate {z['index_and_increment_cost']}; global reservation OPEN";rankruntime[i]=tuple(rr)
tab('dom7_rank_entry_widths','dim|call|source|rank|a_old_conditional|cramer_offset|k_vs_integer_B|storage_S_Q201|TR_integer_temp_signed_domain|routeA_uniform_beta|routeA_Phi_internal_generic_cap|routeB_conservative_beta|routeB_Phi_internal_generic_cap|old_slots|source_slots_cap|old_arithmetic|routeB_arithmetic_candidate|arithmetic_slack_not_applied|entry_scope|status',rankrows)
tab('dom7_rank_runtime','dim|call|r|explicit_F|uniform_primitive_count_cap|pivot_search_and_filter_cap|pivot_increment_cap|logical_fraction_result_cap|control|runtime',rankruntime)
# Rank2 table heights are a subdomain, not a new input guard. Record their own values without replacing pre-threshold domain fee.
tab('rank2_table_only','dim|a_table|k_table|S2|TR2|use',[(d,a,k,2*a+1,3*a+1,'Q193 table only; not applied to prior rank(A) guard on all routes') for d,a,k in [(1,1343,1348),(2,1113,1118),(3,1060,1065),(4,20,26),(5,20,26)]])
# Q208/407/410, arithmetic vs actual listsort implementation.
N=5*(9**5-1);assert N==295240;ne=34934068;keyfee=66*N;cmpfee=84*ne;assert keyfee+cmpfee==2953947552
for beta,cost in [(1365,17952440920484),(105,8434470884),(50,945442084)]:assert 220*phi(beta)+A(3)==cost
# use header as frozen, not an assumed key
rb=[x for x in rows(qcp2('rank_basis_cost.tsv')) if list(x.values())[:3]==['7','LH','basis_rows greedy rank']];assert len(rb)==1
rv=list(rb[0].values());assert int(rv[3])==N and int(rv[8])==498 and int(rv[9])==21845
assert N*498*phi(21845)==int(rv[10]);assert 498*phi(65)*N<=int(rv[10])
tab('g7_rank_special_slots','site|source|shape|count_cap|stored|division_result|multiply_result|uniform_beta_operand|generic_Phi_internal_cap|slots|arithmetic_candidate|control|status',[
 ('407/L80','g7.py:77-81','<=6x6; rank<=5; lift norm2<=954 (per completed basis_rows call)',N,45,40,65,65,131,498,N*498*phi(65),'index/runtime separate; no discount yet','Q208 width/count PROOF; arithmetic TEST; old greedy slot replacement candidate only'),
 ('410','threefcl7.py:37 -> g7.py:65-75','4x6; update before <=3 pivots',1,35,30,50,50,101,220,220*phi(50)+A(3),'<=20 A(3)=80 separately, reservation OPEN','Q208 operand PROOF; Phi_V2 fee TEST; dim5 only independent slot'),
 ('full lift rank / lam','dispatch7.py:26 / g7.dispatch','large rows; six columns','as old','OPEN','OPEN','OPEN',21845,43691,'old CP02','retain old','separate','Q208 L80/410 special bounds do not automatically transfer')])
# Record exact version and compare actual sort counterexample only. E(n) source absent, maximum by A00 receipt.
class Key:
 def __init__(self,x):self.x=x
 def __lt__(self,o):trace.append((self.x,o.x));return self.x<o.x
trace=[];assert [k.x for k in sorted(map(Key,[1,2,0]))]==[0,1,2];assert len(trace)>3
tab('sort407','Nmax|Emax_receipt|key_unit|compare_unit|key_cost|compare_cost|sum|local_n3_comparisons|local_sequence|status',[(N,ne,66,84,keyfee,cmpfee,keyfee+cmpfee,len(trace),repr(trace),'Q208 E(n) model TEST; formula absent, max not independently recomputed; CPython listsort control flow binding OPEN')])
# Q208 exact ZD replaces S2D determinant-product certificate envelope. q0 is actual lcm of denominators, not a log envelope.
def lin(s):
 p=s.split(' + ');v=[F(0),F(0)]
 for x in p:
  coef,pow=x.split('*b^');v[int(pow)]=F(coef)
 return tuple(v)
def linstr(x):return f'{x[0]}+({x[1]})b'
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def mul(x,y):return (x[0]*y[0],x[0]*y[1]+x[1]*y[0],x[1]*y[1])
def polyadd(x,y):return tuple(a+b for a,b in zip(x,y))
def scal(x,n):return tuple(n*a for a in x)
def fee(H,m,a):p=add(H,(1,0));return polyadd(scal(mul(p,p),m),scal((*p,F(0)),a))
def ser(p):return ','.join(map(str,p))
oldzr={(int(x['dim']),int(x['rank'])):x for x in rows(s2d('result/zr_early_acceptance.tsv'))}
zrs=[]
for z in rows(s2d('result/layer_widths.tsv')):
 d,r=int(z['dim']),int(z['rank']);a=int(z['a']);off=int(layers[d,r]['x_bits_offset_from_b']);k=lin(z['k']);assert k==(off+1,1)
 q0b=int(z['D0_bits']);oldq=lin(z['old_ZR_certificate_cap']);q=add(k,(q0b+1,0));H=add(q,(7,1));oldH=add(oldq,(7,1)) # w=b+1 and extra6
 assert all(x>=0 for x in add(oldq,scal(q,-1)))
 oldp=fee(oldH,120,136);cand=fee(H,115,76);diff=polyadd(oldp,scal(cand,-1));assert min(diff)>=0
 prev=tuple(map(F,oldzr[d,r]['old_4_closed_coeff'].split(',')));assert (*oldp,0,0)==prev
 zrs.append((d,r,a,off,q0b,linstr(k),linstr(q),linstr(H),linstr(oldq),ser(oldp),ser(cand),ser(diff),0,'q0=lcm denominators(theta0); q0 divides recovered t denominator; legacy bound D0_bits conditional; ZD actual D<=2q0X; no R7 q_accept; net 0 only under inherited widths'))
tab('zr_ZD_layer_costs','dim|rank|a|k_offset_integer_B|q0_bits_cap|k_cap_log_b|certificate_bits_cap_log_b|H_cap_log_b|old_q_log_b|old_4_slot_c0_c1_c2|ZD_candidate_c0_c1_c2|slack_c0_c1_c2|net_new_if_covered|condition',zrs)
oldce=rows(s2d('result/closure_event_ledger.tsv'));ce=[x for x in oldce if x['route']=='ZR'];assert tuple(sum(int(x[k]) for x in ce) for k in ['mul','mod','sub','compare'])==(67,48,24,52)
tab('zr_global_event_addendum','route|event|count|mul|mod|sub|compare|owner',[(x['route'],x['source'],x['event_cap'],x['mul'],x['mod'],x['sub'],x['compare'],x['owner']) for x in ce]+[('ZR total','same successful dispatch',1,67,48,24,52,'Q208/Q209 new global row; no rank2 visit'),('LR2/R7','unchanged rank2 path ledger','mutually exclusive with ZR early','-','-','-','-','Q183 R7-only ledger unchanged; no duplicate shared checks')])
# Actual CPython Fraction source, local structural binding not a new A00 signature.
import fractions
fsha=sha(Path(fractions.__file__).read_bytes());pass;assert __debug__
impl=[]
for name in ('_mul','_div','_add','_sub'):
 src=inspect.getsource(getattr(F,name));impl.append((sys.version.split()[0],fsha,name,sha(src.encode()),'cross gcd before mul/div; denominator gcd before add/sub' if name in ('_mul','_div') else 'denominator gcd before add/sub','local source-pattern TEST, not A00 pin for 3.13.5'))
 assert 'math.gcd' in src
if hasattr(F,'_mul'):assert 'g1 = math.gcd(na, db)' in inspect.getsource(F._mul) and 'g1 = math.gcd(na, nb)' in inspect.getsource(F._div) and 's = da // g' in inspect.getsource(F._sub)
tab('fraction_implementation','python|fractions_sha|method|method_text_sha|local_pattern|status',impl)
# Extract untouched function definitions by AST, with actual frozen dependencies in their own environment.
def defs(blob,names,env):
 t=ast.parse(blob);ls=[n for n in t.body if isinstance(n,ast.FunctionDef) and n.name in names];assert {n.name for n in ls}==set(names);exec(compile(ast.Module(body=ls,type_ignores=[]),'<frozen-defs>','exec'),env);return env
from types import SimpleNamespace
D=defs(cp2('input/src/cl7chain_v4/dom7.py'),{'rank','_c','_isint','check_u','check_Ax'},{'F':F,'gcd':gcd,'DomainError7':ValueError,'CNT':{}})
# Reference tracing of numeric operands and integer temporaries matching the inspected Fraction arithmetic branch.
def fb(x):return max(bit(x.numerator),bit(x.denominator))
def ar(op,a,b):
 n,d,p,q=a.numerator,a.denominator,b.numerator,b.denominator
 if op=='div':
  g=gcd(n,p);h=gcd(q,d);vals=[n//g,p//g,q//h,d//h];raw=[*vals,vals[0]*vals[2],vals[1]*vals[3]];z=a/b
 elif op=='mul':
  g=gcd(n,q);h=gcd(p,d);vals=[n//g,q//g,p//h,d//h];raw=[*vals,vals[0]*vals[2],vals[3]*vals[1]];z=a*b
 else:
  g=gcd(d,q);s=d//g;v=q//g;t=n*v-p*s;g2=gcd(t,g);raw=[g,s,v,n*v,p*s,t,g2,t//g2,s*(q//g2)];z=a-b
 return z,max([fb(a),fb(b),fb(z),*[bit(x) for x in raw]])
def trace_rank(mat):
 mat=[list(map(F,row)) for row in mat];n=len(mat);c=len(mat[0]);piv=0;store=max(fb(x) for row in mat for x in row);tmp=store;oper=store;df=prod=0;legacy=0
 for j in range(c):
  p=next((i for i in range(piv,n) if mat[i][j]),None)
  if p is None:continue
  mat[piv],mat[p]=mat[p],mat[piv]
  for i in range(n):
   if i==piv or not mat[i][j]:continue
   a,b=mat[i][j],mat[piv][j];f,w=ar('div',a,b);df=max(df,fb(f));tmp=max(tmp,w);oper=max(oper,fb(a),fb(b));new=[]
   for col,(aa,bb) in enumerate(zip(mat[i],mat[piv])):
    zz,w=ar('mul',f,bb);prod=max(prod,fb(zz));tmp=max(tmp,w);oper=max(oper,fb(f),fb(bb),fb(aa),fb(zz));out,w=ar('sub',aa,zz);tmp=max(tmp,w);new.append(out)
    if piv==3 and i==1 and j==3 and col==3:
     assert aa==zz;legacy=max(legacy,bit(aa.numerator*zz.denominator),bit(zz.numerator*aa.denominator))
   mat[i]=new;store=max(store,*(fb(x) for x in new))
  piv+=1
 return piv,store,tmp,oper,df,prod,legacy
rng=random.Random(199203);test=[]
for r in range(2,6):
 for a in (1,2,8,16,32,64,128):
  for shape in ('dense','zero_first_col','duplicate_row','forced_swap'):
   for rep in range(4):
    A0=[[rng.randint(-(2**a-1),2**a-1) for _ in range(r)] for _ in range(6)]
    if shape=='zero_first_col':
     for row in A0:row[0]=0
    elif shape=='duplicate_row':A0[0]=A0[1].copy()
    elif shape=='forced_swap':A0[0][0]=0;A0[1][0]=1
    p,s,t,o,f,m,l=trace_rank(A0);assert D['rank'](A0)==p;assert s<=S[r][0]*a+S[r][1] and t<=T[r][0]*a+T[r][1],(r,a,shape,s,t)
    test.append((r,a,shape,rep,p,s,t,o,S[r][0]*a+S[r][1],T[r][0]*a+T[r][1],'PASS local reference trace'))
tab('dom7_rank_replay','r|input_a_cap|case|rep|rank|stored_observed|integer_temp_observed|operand_observed|S_cap|T_cap|result',test)
Q201mat=[[130664033,2471714977,335478002,2763930130],[1749649984,2313157123,3271189625,3344951217],[2932524828,-3034596220,405889916,-1788116613],[-1998940614,3835714564,-508087649,-3489484951],[-2529138042,-1243634956,1798500803,-145438058],[-4237352048,-2518148019,3620120712,-221864440]]
p,s,t,o,f,m,l=trace_rank(Q201mat);assert l==277 and t<=264 and D['rank'](Q201mat)==p==4
tab('TR_counterexample','case|a|r|old_raw_cross_product|old_TR_claim|local_cross_gcd_temp_observed|status',[('Q201 section7',32,4,l,264,t,'old raw path COUNTEREXAMPLE by A00; local cross-gcd pattern TEST')])
# Rank-five initial k and count. Actual alpha=sum |x_i|; exact rational logs bounded by integer powers.
assert 3**200<2**317 and 4**4819>2**2000*3**4819
koff=lg(factorial(5)*top[1]**4);assert koff==73

def count319(alpha):
 mu=2*alpha*3**bit(alpha);X=5*mu*mu;LX=bit(X);sw=ceil(F(6*LX*4819,2000));gso=8*sw+15;return bit(mu),LX,sw,gso,166*gso
example=[]
for B in (32,64,128,1024):
 k=B+koff;al=5*(2**k-1);mb,LX,sw,gso,ops=count319(al);example.append((B,k,bit(al),mb,LX,sw,gso,ops,'conditional integer-B example, not measured runtime'))
tab('site319_count_examples','integer_speed_bits_B|k_cap_B_plus_73|alpha_bits|mu1_bits|logX_int_upper|swap_cap|GSO_cap|GSO_Fraction_ops_cap|scope',example)
# Replay actual initial coordinates from four frozen natural dim1 case receipts; no complete dispatch.
cases=json.loads(cp2('result/cases.json'));natural=[x for x in cases if x['category']=='natural-dim1'];assert len(natural)==4
samples=[];fp=[];greedy=[]
with tempfile.TemporaryDirectory() as tmpdir:
 tmp=Path(tmpdir);z=ZipFile(BytesIO(s2c('inputs/PT019-Q190-A06-CP2.zip')))
 for n in z.namelist():
  if n.startswith('input/frozen/') and n.endswith('.py'):
   p=tmp/n.removeprefix('input/frozen/');p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(z.read(n))
 sys.path.insert(0,str(tmp));sys.dont_write_bytecode=True
 g7=importlib.import_module('g7');g1=importlib.import_module('g1');c6=importlib.import_module('chain6');Z=importlib.import_module('zrd4')
 for x in natural:
  u=x['u'];lv=g7.lifts(u);assert g7.rank(list(lv))==1;bl=g7.basis_rows(list(lv));assert len(bl)==1
  K=g7.int_kernel(bl,6);AA=[[K[q][i] for q in range(5)] for i in range(6)];xx=c6.solve(AA,u);D['check_Ax'](u,AA,xx,5,'actual-rank5-prefix',True)
  B=bit(max(u));k=max(map(bit,xx));al=sum(map(abs,xx));assert k<=B+koff and max(bit(t) for row in AA for t in row)<=17
  mb,LX,sw,gso,ops=count319(al);calls=[0]
  def prof(fr,event,arg):
   if event=='call' and fr.f_code is Z.gso.__code__:calls[0]+=1
  sys.setprofile(prof)
  try:R,swactual,phi0,*_=g1.relation_basis5(xx)
  finally:sys.setprofile(None)
  assert swactual<=sw and calls[0]<=8*swactual+15 and calls[0]<=gso
  samples.append((x['id'],B,repr(xx),k,B+koff,al,mb,LX,sw,swactual,gso,calls[0],ops,'frozen initial lift/kernel/solve and G1 local; no full dispatch'))
 # independent recheck exact obstruction for 3 concrete FP local probes, not FP fix or full-chain replay
 v=[0,0,1,1,2,2];w=[1,2,2,3,0,1];four=[[-1,0,-1,1,0,0],[-1,0,0,0,-1,1],[-1,1,0,0,1,-1],[-2,-2,0,2,-1,0]]
 assert g7.rank(four)==4 and 23*sum(map(abs,w))==207
 for e in (55,60,100):
  Q=2**e;u=[Q*a+b for a,b in zip(v,w)];lv=g7.lifts(u);assert len(lv)==1772 and g7.rank(list(lv))==4
  assert all(tuple(h) in lv and sum(a*b for a,b in zip(h,v))==sum(a*b for a,b in zip(h,w))==0 for h in four)
  fp.append((e,len(lv),4,'local COUNTEREXAMPLE per Q209','not high-rank reachable for these u; (d) e55 passes / e60,100 fails by A00 receipt only','other natural high-rank reachability OPEN; no code change'))
 # Local six-column special rank widths using norm-constrained data, rank<=5 by zero last column; 410 uses 4 rows.
 for n,scap,fcap,mcap in [(6,45,40,65),(4,35,30,50)]:
  for i in range(80):
   aa=[[rng.randint(-10,10) for j in range(6)] for _ in range(n)]
   if n==6:
    for row in aa:row[-1]=0
   assert max(sum(x*x for x in row) for row in aa)<=954
   p,s,t,o,f,m,l=trace_rank(aa);assert p==g7.rank(aa);assert s<=scap and f<=fcap and m<=mcap and o<=mcap
   greedy.append((n,i,p,s,f,m,o,t,scap,fcap,mcap,'PASS local norm domain; not full listsort'))
 sys.path.remove(str(tmp))
tab('site319_actual_prefix','case|B|x|actual_k|k_cramer_cap|actual_alpha|mu_bits_cap|LX|sw_cap|sw_observed|GSO_cap|GSO_observed|GSO_F_ops_cap|scope',samples)
tab('site319_contract','site|source|dispatch_cap_d1_to_d5|actual_k|general_k|alpha|mu1|X|sw|GSO|arithmetic_scope|runtime',[(319,'g2cl7.py:81 -> g1.py:26-32','1/0/0/0/0','bitlen(max abs(x_i)); see actual_prefix','k<=B+73 (B integer speed bitlen); k<=b+74 in legacy log model','sum abs(x_i)<=5(2^k-1)','2 alpha 3^bitlen(alpha)','5 mu1^2','ceil(6 bitlen(X)*4819/2000)','8sw+15, <=166 F ops/call','Q201 source/count PROOF; same sw old count 8sw+16 covers; width/alpha and other LLL operations remain conditional; no change to total','ext_unit not in 319; IE/LLL continuous temps/G6/object costs OPEN')])
tab('g7_special_rank_replay','rows|case|rank|observed_store|observed_div|observed_prod|observed_operand|observed_integer_temp|signed_store|signed_div|signed_prod|scope',greedy)
tab('fp_reachability_update','e|lift_count|dim|local_status|exact_routing|remaining',fp)
# Recorded successful ZR certificates: no theta0 or x captured in the receipts, do not label upper q0 as actual.
d4=defs(cp2('input/src/cl7chain_v4/d4cl7.py'),{'ok'},{})
g2=defs(cp2('input/src/cl7chain_v4/g2cl7.py'),{'accept_strict'},{'d4':SimpleNamespace(**d4)})
minsafe=defs(cp2('input/src/cl7chain_v4/dispatch7.py'),{'minsafe'},{})['minsafe']
hits=[]
for x in cases:
 if not x['category'].startswith('natural-dim'):continue
 z=x['result'];how=z['how']
 if not how.startswith('ZR'):continue
 u=x['u'];a,D0=z['a'],z['D'];assert g2['accept_strict'](u,a,D0) and d4['ok'](u,a,D0) and 7*minsafe(u,a,D0)>D0
 hits.append((x['id'],z['dim'],how,bit(max(u)),bit(D0),D0,'NOT RECORDED','NOT RECORDED','strict and outer closed/minsafe pass; no fabricated q0/x; new ZD budget uses corresponding layer bound'))
assert len(hits)==3
tab('zr_observed_hits','case|dim|exit|B|certificate_bits|D|actual_q0|actual_k|scope',hits)
# Explicit change log, no global cost composition, no frozen changes.
tab('differences','item|previous|S3_update|evidence|status',[
 ('A268','author audit','268 TEST accepted by Q209; 29 missing Qwen details remain local','S2D manifest; Q209 section1','TEST'),
 ('dom7.rank storage','4^r a+(4^r-1)/3','2a+1,3a+3,5a+4,7a+7','Q201 section2; nine entries','PROOF by A00 in domain; heights conditional'),
 ('dom7.rank TR','generic bound','3a+1,5a+4,8a+8,13a+12 only verified arithmetic pattern','Q201 section2,7; local pin','conditional local binding; old implementation counterexample'),
 ('319','k=1348 example withdrawn','k<=B+73; actual k in four prefixes','Q201 section4; CP02 Cramer; Q199 S1','binding/count PROOF by A00; fee conditional'),
 ('410','beta1365 then105','beta50, 945442084 plus control reservation','Q208 section4','operand PROOF; fee TEST'),
 ('407','sort model OPEN','key66 compare84; model amount2953947552; L80 beta65','Q208 sections1-3','model TEST; actual listsort OPEN'),
 ('ZR','S2D determinant-product q cap','ZD actual D<=2q0 X; use current q0/k; 115M+76A; old four slots conditional cover','Q208 section5/Q209 section3','ZD PROOF; fee TEST; ext_unit etc OPEN'),
 ('144','GAP_UNOBSERVED','move out of unobserved in legal LR2-SQ domain only','Q208 section7','PROOF by A00; no base rewrite'),
 ('FP-ORDER-R7','3 local TEST counterexamples, natural OPEN','local COUNTEREXAMPLE by Q209; specific u dim4; general natural OPEN','Q209 section4, exact frozen lift replay','separate engineering card; no patch'),
 ('373/376/389','runtime separate','literal negative indices numeric 0; cold<=34T plus optional positive<=4T; 389<=6 eq + list(u)','Q208 section6','runtime OPEN; no arithmetic double counting'),
 ('295/296/297/299','OLD_SLOT_CONDITIONAL','accepted pre7 coverage; no new fee','Q209 section2','TEST; pow/control/container OPEN')])
tab('open_register','item|remaining|disposition',[
 ('G6','continuous intermediate widths and all callee implementations, ext_unit/J/last congruence','OPEN; no complete primitive proof'),('TR binding','Q201 source pattern checked locally; A00 exact 3.13.5 implementation certification not supplied','conditional; keep Route A default outside signed implementation'),('407','Q207 E(n) formula absent; CPython listsort run/gallop/power/merge worst case not bound','model amount by receipt, not actual worst cost'),('319','rank5 k fixed; old LLL alpha/X widths and non-GSO operations still reconcile','no net delta claimed'),('410','control <=20A(3), global allocation; fee separate','conditional slot; no total yet'),('ZR','q0 exact/upper distinction, beta_ZR B_R row Euclidean norm, ext_unit integer chain, actual q0/k not recorded on three prior hits','conditional old slot; no new full dispatch'),('FP-ORDER','high/low rank versions and general natural reachability','OPEN; separate engineering card'),('source provenance','Q208/Q209 from user pasted text, no originating archive; Q207 not supplied','receipt only; preserve old archives'),('P6/P7/T6','no totals, no regression executed','next checkpoint only')])
tab('summary','item|value',[('verified_manifest_and_cross_rows',len(checks)),('A268_TEST',268),('dom7_entry_rows',len(rankrows)),('dom7_local_replay',len(test)),('g7_special_rank_local_replay',len(greedy)),('rank5_actual_prefix',len(samples)),('ZR_layers',len(zrs)),('ZR_recorded_hits_rechecked',len(hits)),('FP_specific_lift_recheck',len(fp)),('full_new_dispatch',0),('total_coefficients_modified',0),('stage','S3 TEST/conditional complete; wait next for S4')])
print('Q199 S3 OK',len(checks),len(test),len(greedy),len(samples),len(zrs),len(hits),len(fp))
