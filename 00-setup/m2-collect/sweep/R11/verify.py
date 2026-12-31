#!/usr/bin/env python3
# PT019 R11: standard library, read-only sources, relocation only for analysis scripts.
import argparse, ast, collections, contextlib, csv, hashlib, importlib.util, io, math, re, shutil, subprocess, sys, tempfile
from fractions import Fraction as F
from pathlib import Path
from zipfile import ZipFile
ap=argparse.ArgumentParser()
ap.add_argument('--inputs',type=Path,default=Path(__file__).resolve().parent/'inputs')
ap.add_argument('--out',type=Path,default=Path(__file__).resolve().parent/'result')
args=ap.parse_args(); src=args.inputs.resolve(); out=args.out.resolve();out.mkdir(parents=True,exist_ok=True)
assert __debug__
sha=lambda b:hashlib.sha256(b).hexdigest()
def h(p):return sha(p.read_bytes())
def tab(n,head,rows):
 with (out/(n+'.tsv')).open('w',encoding='utf8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head.split('|'));w.writerows(rows)
def closed(u,a,D):return 0<a<D and all(7*min(a*v%D,D-a*v%D)>=D for v in u)
def eq(u,a,D):return min(7*min(a*v%D,D-a*v%D) for v in u)==D
def data(p):return list(csv.DictReader(p.open(encoding='utf8'),delimiter='\t'))
def check_pin(p,expected):
 assert h(p)==expected,(p,expected,h(p))
 return expected
assert h(src/'PT019-R10-SUPPLY.zip')=='a46051e7b6a6981efaf3403be695ce229dc29e82aeea291368cb94c79ff9c26c'
assert h(src/'PT019-M2-SWEEP-LIST.zip')=='99844875a0b46c231b28a26701472028070ad560f41d3ffc58b6c9ac033e4ba9'
with ZipFile(src/'PT019-M2-SWEEP-LIST.zip') as z:
 assert z.testzip() is None
 n=next(n for n in z.namelist() if n.endswith('LIST.md'))
 rows=[]
 for line in z.read(n).decode().splitlines():
  m=re.match(r'\| S(\d+) \|',line)
  if m and 52<=int(m[1])<=55:rows.append([x.strip() for x in line.strip('|').split('|')])
assert len(rows)==4
tab('frozen_rows','id|row|item|original_status',rows)
with tempfile.TemporaryDirectory(prefix='pt019-r11-') as tmp:
 q=Path(tmp)/'supply';q.mkdir()
 with ZipFile(src/'PT019-R10-SUPPLY.zip') as z:
  assert z.testzip() is None
  z.extractall(q)
 manifest=[];summary=[]
 for m in sorted(q.rglob('SHA256SUMS*')):
  if not m.is_file():continue
  k=0
  for line in m.read_text().splitlines():
   if not line.strip():continue
   expected,n=line.split(maxsplit=1);n=n.removeprefix('*')
   f=m.parent/n;actual=h(f)
   assert actual==expected,(m,n,expected,actual)
   manifest.append((str(m.relative_to(q)),n,expected,actual,'PASS'));k+=1
  summary.append((str(m.relative_to(q)),k,'PASS'))
 assert len(manifest)==1392 and len(summary)==7
 tab('input_verification','manifest|member|expected_sha256|actual_sha256|result',manifest)
 tab('manifest_summary','manifest|entries|result',summary)
 # Verify all actual source bytes against Q211's declared pins, from previous authenticated packs.
 p211=q/'q211';p218=q/'q218'
 source_map={}
 for f in (src/'prev/cl7chain_v4').glob('*.py'):source_map['q132/cl7chain_v4/'+f.name]=f
 source_map.update({'q210/g2cl7_v4.py':src/'prev/q210/g2cl7_v4.py',
 'q172/a02/umn_v2.py':src/'prev/q172/umn_v2.py',
 'srczip/Q058/A/q058/umn.py':src/'prev/q058/umn.py'})
 pins=[]
 for line in (p211/'PT019-Q211-A03.md').read_text().splitlines():
  m=re.match(r'\| 依赖（只读）([^ ]+) .*? \| ([0-9a-f]{64}) \|',line)
  if m and m[1] in source_map:
   n,expected=m.groups();actual=check_pin(source_map[n],expected);pins.append(('Q211',n,actual,'PASS'))
 assert len(pins)==10,len(pins)
 for line in (p218/'cl7chain_v6-lr7/PINS.txt').read_text().splitlines():
  if line.startswith('#'):continue
  mode,expected,n=line.split()
  f=source_map.get(n,q/n)
  if n.startswith('q214/a02/'): f=q/'q219'/Path(n).name
  pins.append(('Q218 '+mode,n,check_pin(f,expected),'PASS'))
 tab('source_pins','source|path|sha256|result',pins)
 # Q211 receipt normalization exactly as original, no complete chain process re-execution.
 norm_ns={}
 exec(compile((p211/'cmp211.py').read_text().split('def h(s)')[0].replace('RD = sys.argv[1]; ',''),'cmp211-norm','exec'),norm_ns)
 norm=norm_ns['norm']
 def normalized(f):
  for ext in ('.fam.tsv','.r7.tsv','.tsv','.stats','.log','.out'):
   if f.name.endswith(ext):return norm(f.name[:-len(ext)],ext,f.read_text())
  raise AssertionError(f)
 a=p211/'reg/run1';b=p211/'reg/run2'
 files=[f for f in sorted(a.iterdir()) if f.suffix!='.err' and f.name!='rc.txt']
 reg=[]
 for f in files:
  g=b/f.name;v=normalized(f);w=normalized(g);assert v==w,f
  reg.append((f.name,sha(v.encode()),sha(w.encode()),'PASS'))
 assert len(reg)==74
 tab('q211_reg_pairs','file|run1_normalized_sha|run2_normalized_sha|result',reg)
 modes=[]
 for d in [a,b]:
  for f in sorted(d.glob('m_old_*.out')):
   g=d/f.name.replace('m_old_','m_v5_');assert f.read_bytes()==g.read_bytes()
   modes.append((d.name,f.name,h(f),h(g),'PASS'))
 assert len(modes)==22
 tab('q211_old_v5','round|file|old_sha|v5_sha|result',modes)
 tv=[]
 for i in range(1,29):
  f=p211/f't1/{i:02}.txt';g=p211/f't2/{i:02}.txt';assert f.read_bytes()==g.read_bytes()
  text=f.read_text()
  verdict='NOT FINISHED' if re.search(r'^T4 NOT FINISHED',text,re.M) else 'PASS' if re.search(r'^T[45] PASS',text,re.M) else 'UNPARSED'
  tv.append((i,h(f),h(g),verdict))
 assert collections.Counter(x[-1] for x in tv)=={'PASS':22,'NOT FINISHED':6},collections.Counter(x[-1] for x in tv)
 for i in (1,2):
  assert b''.join((p211/f't{i}/{j:02}.txt').read_bytes() for j in range(1,29))==(p211/f'test211_run{i}.out').read_bytes()
 assert (p211/'cmp211_run1.txt').read_bytes()==(p211/'cmp211_run2.txt').read_bytes()
 tab('q211_T4_T5','job|h1_sha|h2_sha|historical_verdict',tv)
 # Q218: original generator in isolated mirror, only relocate generator input root.
 mirror=Path(tmp)/'mirror'
 for n,f in source_map.items():
  dst=mirror/n;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(f,dst)
 for n in ['lr7bind.py','lr7ip.py']:
  dst=mirror/'q214/a02'/n;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(q/'q219'/n,dst)
 for n in ['swap211.py','test211.py','mode211.py']:
  dst=mirror/'q211'/n;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p211/n,dst)
 gd=mirror/'q218';gd.mkdir()
 gen=(p218/'gen218.py').read_text()
 gen=gen.replace("R = '/tmp/pt019a/02-m2/q029';",f'R = {str(mirror)!r};',1)
 with contextlib.redirect_stdout(io.StringIO()):
  exec(compile(gen,'gen218-relocated','exec'),{'__file__':str(gd/'gen218.py'),'__name__':'__main__'})
 genrows=[]
 for n in ['cl7chain_v6-lr7/d4cl7.py','cl7chain_v6-lr7/lr7bind6.py','cl7chain_v6-lr7/PINS.txt','d4cl7.diff','lr7bind6.diff','swap218.py','swap218.diff','test218t.py','test218t.diff','mode218.py','mode218.diff']:
  assert (gd/n).read_bytes()==(p218/n).read_bytes(),n
  genrows.append((n,h(gd/n),h(p218/n),'PASS'))
 tab('q218_generator','file|rebuilt_sha|archived_sha|result',genrows)
 # Original hash and comparator, only change original absolute archive path in memory.
 reports=[]
 for lane in ['h1','h2']:
  for name in ['hash218','cmp218']:
   code=(p218/(name+'.py')).read_text().replace('/tmp/pt019a/02-m2/q029',str(q))
   oldargv=sys.argv;sys.argv=[name+'.py',str(p218/'runs'/lane)]
   capture=io.StringIO()
   try:
    with contextlib.redirect_stdout(capture):
     exec(compile(code,name+'-relocated','exec'),{'__name__':'__main__'})
   finally:sys.argv=oldargv
   raw=capture.getvalue().encode();ref=(p218/f'{name}_{lane}.txt').read_bytes()
   assert raw==ref,(name,lane,sha(raw),sha(ref))
   (out/f'{name}_{lane}.txt').write_bytes(raw)
   reports.append((lane,name,sha(raw),sha(ref),len(raw.splitlines()),'PASS'))
 tab('q218_report_rebuild','lane|script|rebuilt_sha|original_sha|lines|result',reports)
 # Independent exact integer certificate checks on all .r7.tsv rows, both configurations and both historical rounds.
 allrows=[];tsvsummary=[];samples=[]
 for lane,oldlane in [('h1','run1'),('h2','run2')]:
  nd=p218/'runs'/lane/'r';od=p211/'reg'/oldlane
  for f in sorted(nd.glob('*.r7.tsv')):
   new=data(f);old=data(od/f.name);assert len(new)==len(old)
   same=0
   for i,(r,o) in enumerate(zip(new,old),1):
    assert tuple(r[k] for k in ['u','A','x'])==tuple(o[k] for k in ['u','A','x'])
    u,A,x=[ast.literal_eval(r[k]) for k in ['u','A','x']]
    assert len(u)==len(A)==6 and len(x)==2 and math.gcd(*x)==1
    assert list(u)==[sum(a*b for a,b in zip(row,x)) for row in A]
    L=max(sum(map(abs,row)) for row in A);assert sum(map(abs,x))<=21*L
    an,Dn,ao,Do=map(int,(r['a'],r['D'],o['a'],o['D']))
    assert closed(u,an,Dn) and closed(u,ao,Do)
    assert eq(u,an,Dn) and Dn.bit_length()<=max(map(abs,u)).bit_length()+3
    assert any(7*abs(v)%Dn==0 for v in u)
    same+=(an,Dn)==(ao,Do)
    allrows.append((lane,f.name,i,repr(u),repr(A),repr(x),an,Dn,ao,Do,int((an,Dn)==(ao,Do)),1))
    if lane=='h1' and i==1:samples.append((f.name,A,x,u,an,Dn))
   tsvsummary.append((lane,f.name,len(new),same,'PASS'))
 assert len(allrows)==3938 and sum(r[-2] for r in allrows)==2
 tab('q218_r7_certificates','lane|file|row|u|A|x|new_a|new_D|old_a|old_D|same_certificate|closed_both',allrows)
 tab('q218_r7_summary','lane|file|calls|same_certificate|result',tsvsummary)
 # Natural-route receipt comparison with original Q213 order, not a new dispatch.
 natural=[];hits=[]
 for i in range(15,24):
  old=(src/f'prev/q213/t1/{i+10:02}.txt').read_text()
  oldr=re.findall(r'^u=([0-9a-f]{16}) max u=.*? dim (\d+) how (\S+)',old,re.M)
  new=(p218/f'runs/h1/a/{i:02}.txt').read_text()
  newr=re.findall(r'^u=([0-9a-f]{16}) max u=.*? dim (\d+) exit (\S+) cert sha (\S+) closed (True|False) \| C_ok (\d+) \{([^}]*)\} \| dispatch family_prep calls (\d+) _CACHE (\d+) \| LR7 calls (\d+) \| Q213 frozen route (\S+)',new,re.M)
  assert len(oldr)==len(newr)>0,(i,len(oldr),len(newr))
  for j,(o,n) in enumerate(zip(oldr,newr),1):
   key,dim,route,cert,cl,co,sites,fp,cache,calls,reported=n
   assert (key,dim,'table' if route=='LR7' else route)==o
   assert reported==o[2] and cl=='True' and fp==cache=='0'
   assert 'ROUTE-MISMATCH' not in new
   if route=='LR7':
    assert calls=='1' and int(co)==(6 if int(dim)<=3 else 5)
    assert all(s+' 1' in sites for s in ['lr7ip.py:330','lr7bind6.py:37','d4cl7.py:32','threefcl7.py:57','dispatch7.py:55'])
    hits.append((key,dim))
   natural.append((i,j,key,dim,o[2],route,cl,co,sites,fp,cache,calls,cert))
  for line in new.splitlines():
   if 'LR7 exit:' in line:assert 'feasibility equal True' in line and 'same (a,D) False' in line
 assert len(natural)==68 and len(hits)==28 and len(set(k for k,d in hits))==24
 tab('q218_natural_receipts','job|row|u_sha16|dim|old_route|new_route|closed_receipt|C_ok|sites|family_prep|cache|LR7_calls|cert_sha16',natural)
 # Re-run a small, explicitly local sample through exact candidate adapter. Only absolute solver path relocated in memory.
 plane=source_map['q132/cl7chain_v4/plane7.py']
 spec=importlib.util.spec_from_file_location('plane7',plane);P=importlib.util.module_from_spec(spec);sys.modules['plane7']=P;spec.loader.exec_module(P)
 ad=p218/'cl7chain_v6-lr7/lr7bind6.py'
 adns={'__file__':str(ad),'__name__':'lr7bind6_local'}
 code=ad.read_text().replace('/tmp/pt019a/02-m2/q029/q214/a02/lr7ip.py',str(q/'q219/lr7ip.py'))
 exec(compile(code,str(ad),'exec'),adns)
 # fail if a local adapter attempts old family construction.
 def forbidden(*a,**k):raise AssertionError('unexpected family_prep')
 P.family_prep=forbidden;P._CACHE.clear()
 rep=[]
 for n,A,x,u,aa,DD in samples:
  a,D=adns['lr7_read'](A,x,u);assert closed(u,a,D) and eq(u,a,D) and not P._CACHE
  rep.append((n,repr(u),a,D,aa,DD,int((a,D)==(aa,DD)),'PASS','local adapter only'))
 for i,e in enumerate([55,60,100],3):
  text=(p218/f'runs/h1/a/{i:02}.txt').read_text()
  Q=2**e; A=[(1,0),(-2,1),(0,1),(1,1),(Q-2,1),(Q-1,1)];x=(3,11)
  m=re.search(r'LR7 exit: A sha ([0-9a-f]{16})',text)
  assert sha(str(A).encode())[:16]==m[1]
  u=[sum(a*b for a,b in zip(row,x)) for row in A]
  m=re.search(r'cert a/D=(?:(\d+)/(\d+)|big) \(sha ([0-9a-f]{16})\)',text)
  a,D=adns['lr7_read'](A,x,u);assert closed(u,a,D) and eq(u,a,D) and not P._CACHE
  assert sha(str((a,D)).encode())[:16]==m[3]
  aa,DD=(int(m[1]),int(m[2])) if m[1] else ('not printed','not printed')
  if m[1]:assert (a,D)==(aa,DD)
  rep.append(('XS0-'+str(e),repr(u),a,D,aa,DD,'sha16 match' if not m[1] else 1,'PASS','local adapter only'))
 tab('q218_local_adapter','sample|u|local_a|local_D|archived_a|archived_D|same_certificate|result|scope',rep)
 A=[(1,0),(0,1),(1,1),(2,1),(3,1),(4,1)];x=(1,2)
 errors=[]
 for label,AA,xx,uu in [('nonprimitive',A,(2,4),None),('zero',A,(1,0),None),('mismatch',A,x,[1]*6),('rank1',[(1,0)]*6,x,None)]:
  try:adns['lr7_read'](AA,xx,uu)
  except P.R7DomainError:errors.append((label,'R7DomainError','PASS'))
  else:raise AssertionError(label)
 solver=adns['lr7ip'];actual=solver.solve
 for label,value,expect in [('MAYBE',{'status':'MAYBE'},'RuntimeError'),('missing',{},'RuntimeError'),('non-dict',42,'RuntimeError'),('FORGED',{'status':'FORGED','a':1,'D':7},'RuntimeError'),('NONE',{'status':'NONE'},'None')]:
  solver.solve=lambda *a,**k:value
  try:
   result=adns['lr7_read'](A,x)
   assert expect=='None' and result is None
   errors.append((label,'None','PASS'))
  except RuntimeError:
   assert expect=='RuntimeError';errors.append((label,'RuntimeError','PASS'))
 solver.solve=actual;assert not P._CACHE
 tab('q218_local_errors','test|observed|result',errors)
 # S052 signed finite bound vs open practical height, all integer arithmetic.
 H=954**2;L=2*H;assert 21*L*H==34789067605152 <2**45
 bds=[]
 for d,e in enumerate([1342,1112,1059,None,None],1):
  P0=(2**e if e is not None else H);LL=2*P0;S=12*P0
  bound=21*LL*P0;T=12*S*S+24*S+24
  bds.append((d,str(P0),str(LL),str(bound),bound.bit_length(),str(T),str(bound<2**55),'finite signed; tight bound OPEN' if e is not None else 'dim4/5 exclusion'))
 tab('S052_bounds','dim|H|L_bound|max_u_bound|max_u_bitlen|T_bound|excludes_2pow55|scope',bds)
 # S053 arithmetic independently check Q226's reported K scale, exact node tree, correction increments.
 K=2434888712519188380;E=37432823210500972277
 assert 2**61<K<2**62
 assert K.bit_length()==62 and E.bit_length()==66
 # prove 2^61 < K < 2^61.1 via exact integer powers; 2^61.05 < K < 2^61.1
 assert K**20>2**1221 and K**10<2**611
 branches=[];prod=1;nodes=1
 for d in range(6,1,-1):
  rad=4*d**3*(d+1)**2*2**(d-1);isq=math.isqrt(rad);br=isq+(isq*isq<rad)+1
  prod*=br;nodes+=prod;branches.append((d,rad,br,prod,nodes))
 assert [r[2] for r in branches]==[1165,538,228,85,25] and nodes==315960399096 and 6*nodes==1895762394576
 tab('S053_nodes','dim|radicand|branch_cap|layer_nodes|cumulative_nodes',branches)
 corr=[]
 for d in range(2,7):
  # lambda_k = ceil(log2(k**k)/2), exact: smallest lambda with 2^(2 lambda)>=k**k.
  lam=[next(l for l in range(40) if 2**(2*l)>=k**k) for k in range(1,d)]
  tot=sum(lam);add=(241*tot+99)//100
  corr.append((d,repr(lam),tot,add))
 assert [x[-1] for x in corr]==[0,3,10,20,34]
 tab('S053_K2_corrections','dim|lambda_k|sum_lambda|ceil_2p41_sum',corr)
 # Scale only, not full K1-K6 recomputation; E as recorded.
 tab('S053_K_scale','K_reported|E_reported|K_bitlen|E_bitlen|K_scale_check|scope',[(K,E,K.bit_length(),E.bit_length(),'2^61.05 < K < 2^61.1','reported Q226 values; original generator not received')])
 # S055 preserve exact historical L_d baseline, not use it as final new model.
 Ld=[]
 for row in data(src/'prev/Q173/route_components.tsv'):
  if row['N']=='7' and row['component']=='LR2-SQ formula and integer closure':
   Ld.append((row['dim_L'],row['exact_coeff_c0_to_c4'],row['frozen_location'],row['status'],'old Q173; not re-priced/new common/exclusive separation'))
 assert [x[0] for x in Ld]==['1','2','3','4','5']
 tab('S055_old_Ld','dim|old_coeff_c0_to_c4|old_frozen_location|old_status|limitation',Ld)
 # q217 citation pin gap Q220 references alternate short SHA not present.
 tab('receipt_scope','item|finding|status',[
 ('Q211','74 normalized regression files; 11 old/v5 pairs x2; 28 T4/T5 pairs; 6 memory cap, no full-chain replay','TEST'),
 ('Q218','115-file normalized hash x2; comparator re-run x2; 1969 r7 rows per round; 45 unparseable comparator units not counted as independently checked certificates','TEST'),
 ('Q218','68 route receipt matches; 28 LR7 hits / 24 distinct, dim5 directed site counters not yet in this round','TEST'),
 ('Q219/Q217','Q217 archive SHA 7fc68817 matches Q219 supplied copy; Q220 cites 022009b8, exact other file not supplied','GAP'),
 ('S053','Q225-A02 k225.py/k225.out missing; Q226 not full K5 independent rerun; K2/E2/Z/Phi_C2 gaps','GAP'),
 ('S055','Q173 historical Ld exists; new model common/exclusive split and matched Ld coefficients / complete LR7 cost not closed','OPEN')])
 print('PASS R11',len(manifest),'manifest entries;',len(reg),'Q211 regression pairs;',len(allrows),'archived LR7 cert pairs;',len(rep),'local adapter replays;',len(errors),'local negative/status tests')
