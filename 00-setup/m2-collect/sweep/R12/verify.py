#!/usr/bin/env python3
# R12 read-only frozen inputs; Python standard library; no external network.
import argparse, ast, collections, contextlib, csv, hashlib, importlib.util, io, json, math, re, shutil, subprocess, sys, tempfile
from fractions import Fraction as F
from pathlib import Path
from zipfile import ZipFile
ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,default=Path(__file__).resolve().parent/'result');ap.add_argument('--inputs',type=Path,default=Path(__file__).resolve().parent/'inputs');args=ap.parse_args();out=args.out.resolve();out.mkdir(parents=True,exist_ok=True);src=args.inputs.resolve();assert __debug__
sha=lambda b:hashlib.sha256(b).hexdigest()
def h(p):return sha(p.read_bytes())
def tab(name,head,rows):
 with (out/(name+'.tsv')).open('w',encoding='utf8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head.split('|'));w.writerows(rows)
def readtsv(p):return list(csv.DictReader(p.open(encoding='utf8'),delimiter='\t'))
def r7rows(p):return [(tuple(ast.literal_eval(r['u'])),tuple(tuple(x) for x in ast.literal_eval(r['A'])),tuple(ast.literal_eval(r['x'])),int(r['a']),int(r['D'])) for r in readtsv(p)]
def closed(u,a,D):return 0<a<D and all(7*min(a*v%D,D-a*v%D)>=D for v in u)
def equ(u,a,D):return min(7*min(a*v%D,D-a*v%D) for v in u)==D
def run(p,argv=(),cwd=None):
 r=subprocess.run([sys.executable,'-I','-S','-B',str(p),*map(str,argv)],cwd=cwd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True,timeout=60);return r.stdout
pins={'PT019-M2-SWEEP-LIST.zip':'99844875a0b46c231b28a26701472028070ad560f41d3ffc58b6c9ac033e4ba9','PT019-R06-SUPPLY.zip':'70d19c72a40a3097cc25bbf04bf3bc5cd8d6368e85dc69c8a792e195f49d2cd4','PT019-R10-SUPPLY.zip':'a46051e7b6a6981efaf3403be695ce229dc29e82aeea291368cb94c79ff9c26c','PT019-R11-SUPPLY.zip':'8c8bec0792dc25535acc15de1142b90dcf4e9c1c66443339bf69e5faff64156d','frozen/dispatch7.py':'8b43b6158c88bd0d599988394f62202f3aea2920b162acceb5be9c4be0b166d4'}
for n,s in pins.items():assert h(src/n)==s
with ZipFile(src/'PT019-M2-SWEEP-LIST.zip') as z:
 assert z.testzip() is None;txt=z.read(next(n for n in z.namelist() if n.endswith('LIST.md'))).decode();rows=[l.strip('|').split('|') for l in txt.splitlines() if re.match(r'\| S05[678] \|',l)];assert len(rows)==3
 tab('frozen_rows','id|row|item|status',[[x.strip() for x in l] for l in rows])
with tempfile.TemporaryDirectory(prefix='pt019-r12-') as td:
 root=Path(td);d={}
 for k in (6,10,11):
  d[k]=root/str(k);d[k].mkdir()
  with ZipFile(src/f'PT019-R{k:02}-SUPPLY.zip') as z:assert z.testzip() is None;z.extractall(d[k])
 q=d[11];prev=d[10];old=d[6];q221=q/'q221';p=q/'q225/a02/pack';man=[];summary=[]
 def manifest(m,resolve,label):
  n=0
  for l in m.read_text().splitlines():
   if not l.strip():continue
   expected,name=l.split(maxsplit=1);name=name.removeprefix('*');f=resolve(name);a=h(f);assert a==expected,(label,name,a,expected);man.append((label,name,expected,a,'PASS'));n+=1
  summary.append((label,n,'PASS'))
 manifest(q/'SHA256SUMS.txt',lambda n:q/n,'R11 supply outer')
 manifest(q221/'SHA256SUMS',lambda n:q221/n,'Q221')
 manifest(p/'SHA256SUMS',lambda n:p/n,'Q225 extracted')
 def cross(n):
  name=n.removeprefix('./')
  if name.startswith('src/'):return prev/'q218/cl7chain_v6-lr7'/Path(name).name if Path(name).name in ('PINS.txt','lr7bind6.py') else (prev/'q219/lr7ip.py' if Path(name).name=='lr7ip.py' else root/'plane7.py')
  for base in (q,prev,old):
   f=base/name
   if f.is_file():return f
  if name=='q219/a02/PT019-Q219-A02.md':return prev/'q219/a02/pack/PT019-Q219-A02.md'
  if name=='PT019-Q225.md':return q/'q225/PT019-Q225.md'
  raise FileNotFoundError(name)
 # plane7 original retrieved from prior R11 source copy, pinned below.
 shutil.copyfile(src/'frozen/plane7.py',root/'plane7.py')
 assert h(root/'plane7.py')=='6f9d792d68e634c9c48a4bc64dbd31316f45a1d3fef5342e4cbe4b6011034c1c'
 manifest(q/'q222/SHA256SUMS',cross,'Q222 cross-directory')
 manifest(q/'q225/SHA256SUMS',cross,'Q225 card cross-directory')
 zp=next((q/'q225/a02').glob('*.zip'));assert h(zp)=='f0f600732cbeba0df94ef57568bdbc39603a795f68b6b10d43fcbc422287497f'
 with ZipFile(zp) as z:
  assert z.testzip() is None;z.extractall(root/'k225zip')
  for n in z.namelist():assert z.read(n)==(p/n).read_bytes()
 manifest(root/'k225zip/SHA256SUMS',lambda n:root/'k225zip'/n,'Q225 inner ZIP')
 tab('manifest_verification','manifest|member|expected|actual|result',man);tab('manifest_summary','manifest|entries|result',summary)
 # Q217 original/paste version comparison; byte pins, not an independent proof of equivalence.
 q217=q/'q217/a00';a=q217/'PT019-Q217-A00-ORIGINAL.md';b=q217/'PT019-Q217-A00.md';assert h(a)=='022009b8ed630e30b633154132dd3145ca23befd5505cf34d15b58581c7c53c3';assert h(b)=='7fc6881738f355ab5b7e96d61c89c3bc5fcd9fa8467d77159954a87878637165'
 la=a.read_text().splitlines();lb=b.read_text().splitlines();assert len(la)==len(lb)==50
 dif=[(i,x,y) for i,(x,y) in enumerate(zip(la,lb),1) if x!=y];assert len(dif)==23
 tab('Q217_versions','role|bytes|sha|split_lines', [('formal',a.stat().st_size,h(a),len(la)),('relay',b.stat().st_size,h(b),len(lb))]);tab('Q217_line_differences','line|formal|relay',dif)
 # S053 generator replay (same author's code) and independently recompute printed recurrences / coefficient sums.
 orig=(p/'k225.out').read_bytes();r1=run(p/'k225.py');r2=run(p/'k225.py');assert r1==r2==orig
 (out/'k225_replay.txt').write_bytes(r1)
 text=orig.decode();rec=[];K,E=1,14;nodes=1;nn=[]
 # Independent affine algebra, preserving actual eta=B+3 and componentwise maxima.
 def add(*xs):return tuple(sum(x[j] for x in xs) for j in range(2))
 def mul(c,x):return tuple(c*t for t in x)
 def mx(*xs):return tuple(max(x[j] for x in xs) for j in range(2))
 def con(c):return (0,c)
 def lg(n):return (n-1).bit_length()
 def lam(n):return ((n**n-1).bit_length()+1)//2
 def child(d,b,hull):
  eta=(1,3);H=add(mul(d,b),con(lam(d)));v=add(H,con(1));t=mul(2*d,H);M=add(t,v,con(1));adj=add(mul(d-1,M),con(lam(d-1)));gam=add(mul(2,t),mul(2,adj),con(lg(d)));U=add(mul(d,gam),con(d+lg(d)+1));Ui=add(mul(d-1,U),con(lg(math.factorial(d-1))));tbr=add(Ui,v,con(lg(d)));bs=add(U,b,con(lg(d)));v1=add(mx(b,add(tbr,U,b,con(lg(d)))),con(1));k=d-1
  def z(beta,nu):
   bo=add(beta,con((k-1+1)//2+2));no=add(mx(eta,nu,add(bo,con(lg(k)+1))),con(2));return mx(bo,no,eta)
  r=z(bs,v1)
  if hull:
   ia=mul(2**(d*(d-1)//2),add(mul(d,add(mul(2,H),con(2))),con(lam(d)+2)));r=mx(r,z(add(ia,b,con(lg(d))),add(mul(2,ia),b,con(lg(d)+2))))
  return r
 br=[math.isqrt(4*d**3*(d+1)**2*2**(d-1)-1)+2 for d in range(6,1,-1)];assert br==[1165,538,228,85,25]
 lines=re.findall(r'level (\d+) d=(\d+) nodes<=(\d+)  b_l <= (\d+)\*X\+(\d+)',text)
 for i,row in enumerate(lines):
  lv,dim,n,k,e=map(int,row);assert (lv,dim,n,k,e)==(i+1,6-i,nodes,K,E);nn.append(nodes);rec.append((lv,dim,n,K,E,'PASS'))
  if i<5:K,E=child(dim,(K,E),i>0);nodes*=br[i]
 assert sum(nn)==315960399096 and 6*sum(nn)==1895762394576
 assert (K,E)==(2434888712519188380,37432823210500972277)
 tab('S053_K4','level|dim|nodes|K|E|result',rec)
 def parsepoly(s):
  parts=s.split(' + ');res={}
  for t in parts:
   m=re.fullmatch(r'(\d+)(?:\*[Xh]\^(\d+))?',t);assert m,t;res[int(m[2] or 0)]=int(m[1])
  return res
 pol={};stage=None;model=None;checks=[];num=[]
 for l in text.splitlines():
  m=re.match(r'== K([56]) model (C2|V2)',l)
  if m:stage,model=m.groups();pol[(stage,model)]={};continue
  m=re.match(r'  (search|interface|accept|box|congruence|TOTAL\(solve\)|C_d\^LR7\(h\))\s+deg (\d+): (.*)',l)
  if m:pol[(stage,model)][m[1]]=parsepoly(m[3]);continue
  m=re.match(r'  dim (\d+)  h=(\d+)  C_d\^LR7 <= (\d+)',l)
  if m:
   dim,hv,actual=map(int,m.groups());calc=sum(v*hv**i for i,v in pol[('6',model)]['C_d^LR7(h)'].items());assert calc==actual;num.append((model,dim,hv,calc,'PASS'))
 for (stage,model),cols in pol.items():
  total=cols['TOTAL(solve)' if stage=='5' else 'C_d^LR7(h)'];deg=max(total)
  for i in range(deg+1):
   calc=sum(cols[c].get(i,0) for c in ('search','interface','accept','box','congruence'));assert calc==total.get(i,0);checks.append((stage,model,'total',i,calc,total.get(i,0),'PASS'))
 for model in ('C2','V2'):
  for c in ('search','box','congruence'):
   p5=pol[('5',model)][c];p6=pol[('6',model)][c]
   for i in range(max(p5)+1):
    calc=sum(v*math.comb(j,i)*2**i*7**(j-i) for j,v in p5.items() if j>=i);assert calc==p6.get(i,0);checks.append(('5->6',model,c,i,calc,p6.get(i,0),'PASS'))
 tab('S053_K5_K6','stage|model|column|power|independent|printed|result',checks);tab('S053_dim_values','model|dim|h|value|result',num)
 # Q221 original analysis scripts: only relocate filesystem root, no source function changes.
 mirror=root/'mirror';mirror.mkdir()
 for k in (10,11):shutil.copytree(d[k],mirror,dirs_exist_ok=True)
 norm_ns={};exec(compile((prev/'q211/cmp211.py').read_text().split('def h(s)')[0].replace('RD = sys.argv[1]; ',''),'cmp211-norm','exec'),norm_ns);norm=norm_ns['norm']
 replay=[]
 for tool in ('hash221','sum221'):
  ss=(q221/(tool+'.py')).read_text().replace('/tmp/pt019a/02-m2/q029',str(mirror));f=root/(tool+'.py');f.write_text(ss)
  for lane in ('h1','h2'):
   rr=run(f,[q221/'runs'/lane]);reference=(q221/(tool+'_'+lane+'.txt')).read_bytes();assert rr==reference,(tool,lane);(out/(tool+'_'+lane+'.txt')).write_bytes(rr);replay.append((tool,lane,sha(rr),'PASS'))
 tab('Q221_replay','script|lane|sha|result',replay)
 # Count and check all original dim5 receipts, recompute actual arithmetic and rerun solver on 30 exact speeds.
 d4=prev/'q218/cl7chain_v6-lr7/d4cl7.py';bind=prev/'q218/cl7chain_v6-lr7/lr7bind6.py';lip=prev/'q219/lr7ip.py';dp=src/'frozen/dispatch7.py'
 for pp,expected in [(d4,'943f1f9743b009bf65a9b3fd3fc221c3ee71d6e26a0b7e28fcb426433384c258'),(bind,'cbc9312b40e7f5f0c351f2218b9549136baa7e24414aad1359e637ba86a7f713'),(lip,'752caa21e9bc224bef297fd949b1fa54a8453311f333f1d4d461c3ec1b9ba873')]:assert h(pp)==expected;pins[pp.name]=expected
 def extractfunc(pp,name,ns):
  t=ast.parse(pp.read_text());f=next(x for x in t.body if isinstance(x,ast.FunctionDef) and x.name==name);exec(compile(ast.Module(body=[f],type_ignores=[]),str(pp),'exec'),ns);return ns[name]
 countns={};tt=ast.parse((q221/'test221.py').read_text());ff=[x for x in tt.body if isinstance(x,(ast.ClassDef,ast.FunctionDef)) and x.name in ('C','cnt')];exec(compile(ast.Module(body=ff,type_ignores=[]),'count-original','exec'),countns);C=countns['C'];cnt=countns['cnt'];ok=extractfunc(d4,'ok',{});acc=extractfunc(lip,'accept',{});ms=extractfunc(dp,'minsafe',{});expr=bind.read_text().splitlines()[36].strip().removeprefix('assert ')
 spec=importlib.util.spec_from_file_location('lr7ip',lip);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 rr=r7rows(prev/'q218/runs/h1/r/dir5.r7.tsv');assert len(rr)==30;drows=readtsv(prev/'q218/runs/h1/r/dir5.tsv');assert len(drows)==30
 sites=['lr7ip.py:330','lr7bind6.py:37','d4cl7.py:32','threefcl7.py:57','dispatch7.py:55'];receipts=[];countrows=[];aggreg=[];sol=[]
 for lane in ('h1','h2'):
  text=(q221/'runs'/lane/'a/dir5_cok.txt').read_text();blocks=re.split(r'(?m)^== call ',text)[1:];assert len(blocks)==30
  inP=cmpP=tries=0
  for i,(bl,(u,A,x,a,D),dr) in enumerate(zip(blocks,rr,drows),1):
   m=re.match(r'(\d+) u=(\[[^\n]+?\]) dim 5 route K1\+reduce12\+certify how table.*?LR7 solve calls 1 status OK m=(\d+) tried=(\[[^\]]*\])',bl);assert m and int(m[1])==i and tuple(ast.literal_eval(m[2]))==u
   tried=ast.literal_eval(m[4]);tries+=len(tried);assert tried[-1]==int(m[3]);assert tuple(ast.literal_eval(dr['u']))==u and (int(dr['a']),int(dr['D']))==(a,D) and dr['dim']=='5' and dr['how']=='table'
   assert tuple(sum(w*v for w,v in zip(row,x)) for row in A)==u and closed(u,a,D) and equ(u,a,D)
   assert f'cert a/D={a}/{D} closed True eq True | Q218 h1 cert {a}/{D} same True' in bl
   assert 'family_prep 0 plane7._CACHE 0' in bl and 'full receipt' in bl
   assert 'full receipt' in bl and re.search(r'full receipt .*?: True',bl)
   recsites=re.findall(r'C_ok site (\S+) -> True ops mul 18/mod 12/sub 6/cmp 14',bl);assert recsites==sites
   assert 'minsafe (apart from C_ok) dispatch7.py:56' in bl and 'ops mul 12/mod 12/sub 6/cmp 11 | L57 eq flag 7*m == D ops mul 1/eq 1 -> True' in bl
   v,n=map(int,re.search(r'lr7ip.py:196 inP (\d+) \(cmp (\d+)\)',bl).groups());inP+=v;cmpP+=n
   receipts.append((lane,i,u,a,D,len(recsites),len(tried),'PASS'))
   if lane=='h1':
    cu,ca,cd=[C(v) for v in u],C(a),C(D)
    for site,fn in zip(sites,[lambda:acc(cu,ca,cd,C(7)),lambda:eval(expr,{'a':ca,'D':cd,'uu':cu}),lambda:ok(cu,ca,cd),lambda:ok(cu,ca,cd),lambda:ok(cu,ca,cd)]):
     v,counts=cnt(fn);assert v and dict(counts)=={'mul':18,'mod':12,'sub':6,'cmp':14};countrows.append((i,site,a,D,18,12,6,14,'PASS'))
    v,counts=cnt(lambda:ms(cu,ca,cd));assert dict(counts)=={'mul':12,'mod':12,'sub':6,'cmp':11} and 7*int(v)==D
    s=mod.solve(list(u));assert s['status']=='OK' and (s['a'],s['D'])==(a,D) and s['tried']==tried;sol.append((i,u,a,D,tried,s['width'],'PASS'))
  assert (inP,cmpP,tries)==(9195,74394,37);aggreg.append((lane,30,150,inP,cmpP,tries,30,0,'PASS'))
 tab('S056_original_receipts','lane|case|u|a|D|sites|tried_count|result',receipts);tab('S056_Cok_source_counts','case|site|a|D|mul|mod|sub|cmp|result',countrows);tab('S056_local_solver','case|u|a|D|tried|width|result',sol);tab('S056_aggregate','lane|cases|C_ok_sites|inP|inP_cmp|coordinate_trials|minsafe|family_prep|result',aggreg)
 # Cache question: parse exact table-exit sequences and all certificates, not wall time inference.
 cache=[];cache_rows=[]
 for lane in ('h1','h2'):
  rc=(q221/'runs'/lane/'rc.txt').read_text();assert len(re.findall(r'rc=0\b',rc))==8 and rc.strip().endswith('DONE')
  for job in ('edge','replay45'):
   r={cfg:r7rows(q221/'runs'/lane/'r'/cfg/(job+'.r7.tsv')) for cfg in ('v5','v6')};assert [x[:3] for x in r['v5']]==[x[:3] for x in r['v6']]
   for cfg,rs in r.items():
    U=collections.Counter(x[0] for x in rs);AA=collections.Counter(x[1] for x in rs);assert len(U)==len(rs);assert (len(rs),len(AA))==((1852,97) if job=='edge' else (19,19))
    for i,(u,A,x,a,D) in enumerate(rs,1):assert tuple(sum(w*v for w,v in zip(row,x)) for row in A)==u and closed(u,a,D);cache_rows.append((lane,job,cfg,i,sha(repr(u).encode()),sha(repr(A).encode()),a,D,'PASS'))
    stats=json.loads((q221/'runs'/lane/'r'/cfg/(job+'.cnt.json')).read_text())['counts'];assert stats.get('lr7ip.solve',0)==(len(rs) if cfg=='v6' else 0);assert stats.get('plane7.family_prep',0)==(len(rs) if cfg=='v5' else 0)
    cache.append((lane,job,cfg,len(rs),len(U),len(rs)-len(U),len(AA),len(set(x[3:] for x in rs)),'PASS'))
 tab('S057_cache','lane|job|cfg|calls|distinct_u|repeats|families|distinct_certificates|result',cache);tab('S057_certificate_recheck','lane|job|cfg|case|u_sha|family_sha|a|D|result',cache_rows)
 # S058 exact matrix counterexample and corrected identity. 2x2 exact arithmetic, no floating point.
 def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
 def adj(A):return ((A[1][1],-A[0][1]),(-A[1][0],A[0][0]))
 def scale(s,A):return tuple(tuple(s*x for x in row) for row in A)
 def tr(A):return tuple(zip(*A))
 def mul(A,B):return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*B)) for row in A)
 E=((F(1,2),F(0)),(F(0),F(1,2)));t=2;M=scale(t,E);inv=scale(1/det(E),adj(E));G=mul(tr(inv),inv);left=scale(det(E)**2,G);right=mul(tr(adj(E)),adj(E));correct=scale(det(M)**2,G);correct2=scale(t*t,mul(tr(adj(M)),adj(M)));assert left==right==((F(1,4),F(0)),(F(0),F(1,4))) and correct==correct2==((F(4),F(0)),(F(0),F(4)))
 tab('S058_exact_counterexample','quantity|matrix|integral',[(n,repr(v),all(F(x).denominator==1 for row in v for x in row)) for n,v in [('E',E),('G',G),('old_detE2G',left),('old_adjTadj',right),('M',M),('correct_detM2G',correct),('correct_t2adjTadj',correct2)]])
 tab('source_pins','input|sha',sorted(pins.items())+[(zp.name,h(zp)),('q225/k225.py',h(p/'k225.py')),('q225/k225.out',h(p/'k225.out')),('Q219-A02',h(prev/'q219/a02/pack/PT019-Q219-A02.md')),('Q220-A00',h(prev/'q220/a00/PT019-Q220-A00.md')),('Q222-A00',h(q/'q222/a00/PT019-Q222-A00.md'))])
 print('PASS manifests',len(man),'outer',summary[0][1],'K5/K6 checks',len(checks),'dim values',len(num),'Q217 differences',len(dif),'Q221 deterministic files per lane',len((out/'hash221_h1.txt').read_text().splitlines())-1,'S056 receipts',len(receipts),'Cok rechecks',len(countrows),'local solves',len(sol),'S057 certs',len(cache_rows))
