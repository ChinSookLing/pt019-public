#!/usr/bin/env python3
# Read-only originals, standard library. No full T6/v5-test chain replay.
import argparse,ast,csv,hashlib,io,itertools,math,re,subprocess,sys,tempfile
from collections import Counter,defaultdict
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile
ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args();root=args.root.resolve();out=args.out.resolve();out.mkdir(parents=True,exist_ok=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
def tab(name,head,rows):
 with (out/(name+'.tsv')).open('w',encoding='utf8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head.split('|'));w.writerows(rows)
def rd(b):return list(csv.DictReader(io.StringIO(b.decode()),delimiter='\t'))
def zopen(b):
 z=ZipFile(io.BytesIO(b));assert z.testzip() is None;return z
checks=[];pins=[]
def pin(n,h):
 b=(root/n).read_bytes();assert sha(b)==h,(n,sha(b));pins.append((n,h,len(b)));return zopen(b)
def mf(z,name,prefix='',label=None,alias=None):
 label=label or name;rows=[]
 for line in z.read(name).decode().splitlines():
  if not line.strip():continue
  h,n=line.split(maxsplit=1);n=n.removeprefix('*').removeprefix('./');p=prefix+n
  if p not in z.namelist() and alias:p=prefix+alias(n)
  assert p in z.namelist(),(label,n,p)
  v=sha(z.read(p));assert v==h,(label,n,p,h,v);rows.append((label,n,p,h,v,'PASS'))
 checks.extend(rows);return len(rows)
r09=pin('PT019-R09-SUPPLY.zip','7bb4e65759c33953b1d10f490bcb428369dc4533e18ac281a2f537ecb6d83b88')
r08=pin('PT019-R08-SUPPLY.zip','a3f5f2ef855e9ed2ad2ffafe0d9b2ffc3fe51b851b8c9e91166d2d303502aa56')
r07=pin('PT019-R07-SUPPLY.zip','1f6c585b955d095793c15bf305862fc65851b668acaab8fb84e1d692f68e1aed')
res=pin('PT019-M2-SWEEP-RESUME.zip','7b5fbd9d68422d8771b3dc31b5d0828d13e7e280c5e2e840633d211053b111c8')
assert mf(r09,'SHA256SUMS.txt',label='R09 supply outer')==234
for n in sorted(x for x in r09.namelist() if x.endswith('/SHA256SUMS')):
 mf(r09,n,n.rsplit('/',1)[0]+'/',alias=lambda s:re.sub(r'^run([12])/',r'hesper-h\1/',s))
ls=res.read('PT019-M2-SWEEP-LIST.zip');assert sha(ls)=='99844875a0b46c231b28a26701472028070ad560f41d3ffc58b6c9ac033e4ba9';z=zopen(ls);ln=next(n for n in z.namelist() if n.endswith('LIST.md'));p=ln.rsplit('/',1)[0]+'/'
mf(z,p+'SHA256SUMS',p,label='v2 list');rows=[]
for line in z.read(ln).decode().splitlines():
 m=re.match(r'\| S(\d+) \|',line)
 if m and 43<=int(m[1])<=51:rows.append([x.strip() for x in line.strip('|').split('|')])
assert len(rows)==9;tab('frozen_rows','id|row|item|original_status',rows)
s4name='q199/gptc-s4/PT019-Q199-GPT-C-S4.zip';b=r09.read(s4name);assert sha(b)=='2dc873a33feb37630ad29a5545be1cdc2d4611d2bdcdf8a9cb42f1791b1760da';s4=zopen(b);p='PT019-Q199-GPT-C-S4/';assert mf(s4,p+'SHA256SUMS',p,label='S4 original')==24
s4rows=rd(s4.read(p+'result/total_candidates.tsv'));assert len(s4rows)==34
coeff=[]
for mode,N in sorted(set((r['mode'],r['N']) for r in s4rows)):
 rr=[r for r in s4rows if (r['mode'],r['N'])==(mode,N)];group=[list(map(F,r['exact_coeff_c0_c4'].split(','))) for r in rr if r['dim']!='max'];mx=[max(a) for a in zip(*group)];final=next(r for r in rr if r['dim']=='max');assert mx==list(map(F,final['exact_coeff_c0_c4'].split(',')));assert list(map(math.ceil,mx))==list(map(int,final['ceil_coeff_c0_c4'].split(',')));coeff.append((mode,N,len(group),','.join(map(str,mx)),','.join(map(str,map(math.ceil,mx))),'MATCH'))
tab('S040_coeffmax','mode|N|families|exact_c0_c4|ceil_c0_c4|status',coeff)
t6name='q199/gptc-t6/PT019-Q199-GPT-C-T6-FINAL.zip';b=r09.read(t6name);assert sha(b)=='45ad95492e1d624ef3d744002d86e3126edae0a4bfc4a32fa2ff7dc9bf4cc364';t6=zopen(b);assert mf(t6,'SHA256SUMS',label='T6 FINAL original')==124
base=rd(t6.read('result/full_baseline_compare.tsv'));assert len(base)==30;compare=[]
for r in base:
 assert r['v10_receipt_sha']==r['actual_v10u_sha']
 for j in (1,2):
  b=t6.read(f"result/raw/{j}/{r['case']}/{r['file']}");h=sha(b);assert h==r['v10_receipt_sha'];compare.append((j,r['case'],r['file'],r['v10_receipt_sha'],h,'PASS'))
assert len(compare)==60;tab('S041_T6_original_sha','run|case|file|expected|actual|status',compare)
call=rd(t6.read('result/binding_calls.tsv'));assert len(call)==14 and all(r['rc']=='0' and r['expected_calls']==r['actual_calls'] for r in call);assert sum(int(r['actual_calls']) for r in call)==12308
cert=rd(t6.read('result/closed_certificates.tsv'));assert len(cert)==14713
for r in cert:
 N,a,D=int(r['N']),int(r['a']),int(r['D']);u=list(map(int,r['u'].split(',')));assert 0<a<D and all(v and N*min(a*v%D,D-a*v%D)>=D for v in u)
tab('S041_T6_original_counts','item|count|scope',[('raw file SHA',60,'two archived rounds, actual bytes'),('process rc0',14,'archived receipts'),('U2 actual calls',12308,'archived binding counts'),('integer certificates revalidated',len(cert),'exact arithmetic on recorded certificates, not new process')])
s2c=zopen(r08.read('q199/gptc-s2c/PT019-Q199-GPT-C-S2C.zip'));c2=zopen(s2c.read('PT019-Q199-GPT-C-S2C/inputs/PT019-Q190-A06-CP2.zip'));mf(c2,'SHA256SUMS',label='Q190 CP2 frozen')
froz='input/frozen/';src='input/src/cl7chain_v4/';old=c2.read(src+'g2cl7.py');new=r09.read('q210/g2cl7_v4.py');assert sha(old)=='9c0c4d1b6487846772f5df5936d14fdffd059c5df365e1183c36f42b7a0f58fe';assert sha(new)=='e87706427e75f15974c24b83238ec016488927589e601eea8526751cf5eceebb';assert sha(c2.read('input/a49v2.zip'))=='a67b381d087f3cf3ea6fbede520390f6fdd0c45fff6e956de06cd4507ab7bff6'
def extract(b,names,env):
 nodes=[x for x in ast.parse(b).body if isinstance(x,ast.FunctionDef) and x.name in names];assert {x.name for x in nodes}==set(names),(names,[x.name for x in nodes]);exec(compile(ast.Module(body=nodes,type_ignores=[]),'frozen-extract.py','exec'),env);return env
seq=[]
class K:
 def __init__(self,v):self.v=v
 def __lt__(self,o):seq.append((self.v,o.v));return self.v<o.v
assert [x.v for x in sorted(map(K,[1,2,0]))]==[0,1,2] and len(seq)>3
tab('S043_sort_counterexample','python|input|comparisons|count|rejected_bound|status',[(sys.version.split()[0],repr([1,2,0]),repr(seq),len(seq),3,'COUNTEREXAMPLE')])
m=SimpleNamespace(**extract(c2.read(froz+'m2_first.py'),{'rank_exact','int_kernel'},{'Fr':F}));dot=extract(c2.read(froz+'chain6.py'),{'dot'}, {})['dot']
with tempfile.TemporaryDirectory(prefix='pt019-r10-') as tmp:
 td=Path(tmp);s4.extractall(td);sp=td/'PT019-Q199-GPT-C-S4';orig={x.name:x.read_bytes() for x in (sp/'result').glob('*.tsv')};assert len(orig)==17
 rep=[]
 for run in (1,2):
  d=td/f's4-{run}';r=subprocess.run([sys.executable,'-I','-S','-B',str(sp/'recalc.py'),str(d)],cwd=sp,capture_output=True,timeout=90);assert r.returncode==0,r.stderr.decode();act={x.name:x.read_bytes() for x in d.glob('*.tsv')};assert orig==act,(set(orig)^set(act));rep.extend((run,k,sha(v),sha(act[k]),'PASS') for k,v in sorted(orig.items()))
 tab('S040_S4_replay','run|file|expected|actual|status',rep)
 (td/'old.py').write_bytes(old);(td/'mk210.py').write_bytes(r09.read('q210/mk210.py'));rebuild=[]
 for j in (1,2):
  f=td/f'new{j}.py';rr=subprocess.run([sys.executable,'-I','-S','-B',str(td/'mk210.py'),str(td/'old.py'),str(f)],capture_output=True,timeout=20);assert rr.returncode==0 and f.read_bytes()==new;rebuild.append((j,sha(new),sha(f.read_bytes()),'PASS'))
 tab('S047_patch_rebuild','run|expected|actual|status',rebuild)
 a49=td/'a49';a49.mkdir();zopen(c2.read('input/a49v2.zip')).extractall(a49);sys.path.insert(0,str(a49));import selector
 env={'F':F,'math':math,'CNT':Counter(),'REC':[],'MAXIN':defaultdict(int),'CL':SimpleNamespace(a49_select=selector.select),'A49Domain':ValueError};extract(c2.read(src+'cl7bind.py'),{'a49_w6'},env)
 G=[]
 for b in (old,new):
  e={'F':F,'floor':math.floor,'gcd':math.gcd,'math':math,'itertools':itertools,'ROWS':6,'M':m,'dot':dot,'STATS':{'tau':0},'CLB':SimpleNamespace(a49_w6=env['a49_w6'])};extract(b,{'nrm','w6','umn_r7'},e);G.append(e)
 t=ast.parse(r09.read('q210/test210.py'));fn=next(x for x in t.body if isinstance(x,ast.FunctionDef) and x.name=='T3c');A3=ast.literal_eval(next(x.value for x in fn.body if isinstance(x,ast.Assign) and any(isinstance(y,ast.Name) and y.id=='A' for y in x.targets)))
 def probe(A,e):
  captured={};fun=e['umn_r7']
  def trace(f,event,arg):
   if f.f_code is fun.__code__ and event in ('line','return') and 'm' in f.f_locals:
    for k in ('m','reps','lines'):captured[k]=f.f_locals[k]
   return trace
  sys.settrace(trace)
  try:
   v=fun(A);status='OK';assert all(v[1]*sum(map(abs,a))<=e['nrm'](dot(a,v[0]))-F(1,7) for a in A)
  except AssertionError:v=None;status='AssertionError'
  finally:sys.settrace(None)
  return status,v,captured
 def fam(Q):return [[1,0,0],[0,1,0],[Q,1,0],[Q+1,1,0],[0,0,1],[1,0,1]]
 angles=[]
 for ex in (30,53,55,60,100):
  A=fam(1<<ex);o,n=[probe(A,e) for e in G];assert n[0]=='OK';assert o[0]==('OK' if ex==30 else 'AssertionError');assert (o[1]==n[1])==(ex==30)
  U=extract(c2.read(froz+'umn.py'),{'det','construct'},{'math':math});Q=1<<ex;S=[(1,0),(0,1),(1,1),(2,1),(Q,1),(Q+1,1)]
  try:U['construct'](S);u='OK'
  except AssertionError:u='AssertionError'
  assert u==('OK' if ex==30 else 'AssertionError')
  angles.append((ex,math.atan2(1,Q).hex(),math.atan2(1,Q+1).hex(),o[0],n[0],u,repr(n[2]['m']),repr(n[1]),'local helpers + direct selector; no full dispatch'))
 tab('S044_S047_local_angles','e|atan2_Q|atan2_Qplus1|old_r3|patched_r3|old_rank2|patched_m|patched_centre|scope',angles)
 o,n=[probe(A3,e) for e in G];assert o[0]==n[0]=='OK' and o[1]!=n[1];fo=[v[1] for v in o[2]['reps']];xo=[v[1] for v in n[2]['reps']];assert xo==[0,5,1,2]; print('T3c local:',fo,xo,[v[0].hex() for v in o[2]['reps']],flush=True)
 tab('S045_T3c','A|old_order|exact_order|old_angles_hex|old_m|new_m|old_centre|new_centre|scope',[(repr(A3),repr(fo),repr(xo),repr([v[0].hex() for v in o[2]['reps']]),repr(o[2]['m']),repr(n[2]['m']),repr(o[1]),repr(n[1]),'both centres pass; local float order/ties reported explicitly; original historical no-tie receipt distinct')])
 # Independent new no-tie witness: integer-coordinate conversion can reverse exact angles.
 import random
 rng=random.Random(210045);Q=1<<70
 for trial in range(1,20001):
  a=rng.randrange(Q,2*Q);b=rng.randrange(Q,2*Q);k=rng.randrange(2,11);c=k*a+rng.randint(-64,64);d0=k*b+rng.randint(-64,64)
  cross=a*d0-b*c;f=math.atan2(b,a);g0=math.atan2(d0,c)
  if cross and (f-g0)*cross>0:break
 else:raise AssertionError('no no-tie witness')
 A=[[1,0,0],[0,1,0],[a,b,0],[c,d0,0],[0,0,1],[1,0,1]]
 o,n=[probe(A,e) for e in G];assert o[0]==n[0]=='OK' and o[1]!=n[1]
 fo=[v[1] for v in o[2]['reps']];xo=[v[1] for v in n[2]['reps']];angles=[v[0] for v in o[2]['reps']];assert fo!=xo and len(set(angles))==len(angles)
 tab('S045_new_no_tie','seed|trial|A|cross|old_order|exact_order|old_angles_hex|old_m|new_m|old_centre|new_centre|scope',[(210045,trial,repr(A),cross,repr(fo),repr(xo),repr([v.hex() for v in angles]),repr(o[2]['m']),repr(n[2]['m']),repr(o[1]),repr(n[1]),'new directed local witness, not original T3c or natural dispatch')]);sys.path.pop(0)
 q213=td/'q213';q213.mkdir()
 for name in r09.namelist():
  if name.startswith('q213/') and not name.endswith('/'):
   dest=td/name;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(r09.read(name))
 replays=[]
 for j in (1,2):
  dd=q213/f't{j}';files=[(dd/f'{i:02d}.txt').read_bytes() for i in range(1,43)];h=sha(b''.join(files));hg=sha(b''.join(files)+(dd/'rc.txt').read_bytes());assert h=='53ff45e37576a789e5736ba08965db633a6e4bc744652f048df8c92feb73f8a2' and hg=='4f18100824e5e2813767c022721d32963117c35d9029170cce05f365836f33cb';first=re.findall(r'job (\d+) rc=(\d+)',(dd/'rc.txt').read_text());assert len(first)==48 and [int(i) for i,c in first if c=='1']==list(range(13,19));final={int(i):int(c) for i,c in first};assert len(final)==42 and set(final.values())=={0}
  r=subprocess.run([sys.executable,'-I','-S','-B',str(q213/'ana213.py'),str(dd)],capture_output=True,timeout=20);assert r.returncode==0 and r.stdout==(q213/f'ana213_run{j}.txt').read_bytes();replays.append((j,42,h,hg,sha(r.stdout),'PASS'))
 assert all((q213/'t1'/f'{i:02d}.txt').read_bytes()==(q213/'t2'/f'{i:02d}.txt').read_bytes() for i in range(1,43));tab('S049_Q213_receipts','run|jobs_rc0|42_txt_sha|plus_rc_sha|analysis_sha|status',replays)
 d=td/'frozen';d.mkdir()
 for name in c2.namelist():
  if name.startswith(froz) and not name.endswith('/'):
   f=d/name[len(froz):];f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(c2.read(name))
 sys.path.insert(0,str(d));import g7
 assert sha(Path(g7.__file__).read_bytes())=='da32a0a335ac85c0a1edcb359d5aa8f790ea88025c9e4086da124216fd2730fa'
 g=[]
 for ex in (55,60,100):
  Q=1<<ex
  for family,u,A,x,count in [('XS0',[3,5,11,14,3*Q+5,3*Q+8],[(3,0),(5,0),(11,0),(14,0),(0,1),(3,1)],(1,3*Q+5),684),('A00',[1,2,3,4,Q,Q+1],[(1,0),(2,0),(3,0),(4,0),(0,1),(1,1)],(1,Q),2274)]:
   rr=g7.dispatch(u);assert rr and rr['nlifts']==count and rr['A']==A and rr['x']==x;L=max(sum(map(abs,a)) for a in A);assert sum(map(abs,x))>21*L and g7.rank(rr['gens'])==4
   g.append((family,ex,repr(u),count,4,repr(A),repr(x),L,sum(map(abs,x)),21*L,'LR2-SQ threshold; actual g7 dispatch only, upstream entry/d and chain receipts archived'))
 tab('S049_natural_lift_HNF','family|e|u|lifts|dim|A|x|L|x_l1|threshold|scope',g)
 q214=td/'q214';q214.mkdir()
 for name in ('lr7ip.py','lr7bind.py','t214.py'):(q214/name).write_bytes(r09.read('q214/a02/'+name))
 (q214/'plane7.py').write_bytes(c2.read(src+'plane7.py'));sys.path.insert(0,str(q214));import lr7ip,lr7bind,plane7
 assert sha(Path(lr7ip.__file__).read_bytes())=='752caa21e9bc224bef297fd949b1fa54a8453311f333f1d4d461c3ec1b9ba873';assert sha(Path(lr7bind.__file__).read_bytes())=='6b91107afb27ffd0cfb4c09fbdfb3fe77c456914c28a6c9628af016904bbbb02'
 h=[]
 for mode in ('a00','big','brute','none','table','tight','xs0'):
  b=r09.read('q214/a02/hesper-h1/'+mode+'.out');assert b==r09.read('q214/a02/hesper-h2/'+mode+'.out');h.append((mode,sha(b),sha(b),'PASS archived original receipt'))
 tab('S050_Q214_receipts','mode|h1_sha|h2_sha|status',h)
 ip=[]
 for ex in (55,60,100):
  Q=1<<ex
  for family,A,x in [('XS0-real',[(3,0),(5,0),(11,0),(14,0),(0,1),(3,1)],(1,3*Q+5)),('A00-local',[(1,0),(0,1),(1,1),(2,1),(Q-2,1),(Q-1,1)],(1,2))]:
   u=[dot(row,x) for row in A];a,D=lr7bind.lr7_read(A,x,u);assert 0<a<D<=7*max(map(abs,u)) and all(7*min(a*v%D,D-a*v%D)>=D for v in u) and not plane7._CACHE
   ip.append((family,ex,repr(u),a,D,D.bit_length(),max(map(abs,u)).bit_length()+3,len(plane7._CACHE),'PASS direct candidate adapter, not full CL7'))
 tab('S050_LR7IP_local','family|e|u|a|D|D_bits|B_plus3|cache|scope',ip)
 total=1;prod=1;nodes=[]
 for r,n in zip(range(6,1,-1),(1165,538,228,85,25)):
  prod*=n;total+=prod;nodes.append((r,n,prod,total))
 assert total==315960399096 and 6*total==1895762394576;tab('S050_node_bound','rank|child_cap|level_cap|cumulative_nodes',nodes)
P=954**2;L=2*P;assert 21*L**2==69578135210304 and 21*L*P==34789067605152<2**45
rr=[]
for e in (1342,1112,1059):
 H=2**e;S=12*H;T=12*S*S+24*S+24;rr.append((e,2*H,S,T,'fixed N=7 natural tail bound; not measured resources'))
rr.append(('dim4/5',L,12*P,12*(12*P)**2+24*12*P+24,'HNF bound; max u <= 21 L P'))
tab('S048_natural_bounds','family_e|L_cap|S_cap|T_cap|scope',rr)
efn=extract(r08.read('q207/a02/s407.py'),{'minrun','Pclosed','envelope'},{'math':math});N=5*(9**5-1);maxval=max((efn['envelope'](n),n) for n in range(5,N+1));assert maxval==(34934068,N) and 66*N+84*maxval[0]==2953947552
tab('S051_sort_model','n_max|Emax|conditional_cost|scope',[(N,maxval[0],66*N+84*maxval[0],'Q208/Q212 target CPython 3.12.16 full listsort source binding GAP; local interpreter '+sys.version.split()[0])])
for label,z,n,terms in [('Q208',r08,'q208/a00/PT019-Q208-A00.md',['COUNTEREXAMPLE','listsort']),('Q212',r09,'q214/PT019-Q212-A00.md',['P5-b','v5-test','GAP']),('Q216',r09,'q216/a00/PT019-Q216-A00.md',['PROOF','OPEN']),('Q217',r07,'q217/a00/PT019-Q217-A00.md',['PROOF','OPEN','TEST'])]:
 b=z.read(n);assert all(t in b.decode() for t in terms);pins.append((n,sha(b),len(b)))
for n in ('q210/test210_run1.out','q210/test210_run2.out'):assert sha(r09.read(n))=='6be1010e24ff1204ef89b68d05ab7ec8a735a2b625bc997161f0236e5eb60063'
tab('manifest_verification','scope|manifest_member|actual_member|expected|actual|status',checks);tab('source_pins','member|sha256|bytes',pins)
print('manifest rows',len(checks),'S4 TSV x2',len(rep),'T6 cert',len(cert),'Q213 jobs x2',84,'local HNF',len(g),'LR7IP adapter',len(ip),'python',sys.version.split()[0])
