#!/usr/bin/env python3
# R13: standard library only; WEB OFF; source read-only; assertions enabled.
import argparse, ast, collections, csv, hashlib, io, json, math, re, shutil, subprocess, sys, tempfile
from fractions import Fraction as F
from pathlib import Path
from zipfile import ZipFile
assert __debug__
here=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,default=here/'result');a=ap.parse_args()
out=a.out.resolve();out.mkdir(parents=True,exist_ok=True);ins=here/'inputs'
sha=lambda b:hashlib.sha256(b).hexdigest()
h=lambda p:sha(p.read_bytes())
def tab(name,head,rows):
 with (out/(name+'.tsv')).open('w',encoding='utf8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head.split('|'));w.writerows(rows)
def rows(p):return list(csv.DictReader(p.open(encoding='utf8'),delimiter='\t'))
def run(p,argv=()):
 r=subprocess.run([sys.executable,'-I','-S','-B',str(p),*map(str,argv)],capture_output=True,timeout=60,check=True)
 return r.stdout,r.stderr
def closed(u,a,D):return 0<a<D and all(7*min(a*v%D,D-a*v%D)>=D for v in u)
def margin(u,a,D):return min(7*min(a*v%D,D-a*v%D)-D for v in u)
def r7(p):return [(tuple(ast.literal_eval(r['u'])),tuple(tuple(a) for a in ast.literal_eval(r['A'])),tuple(ast.literal_eval(r['x'])),int(r['a']),int(r['D'])) for r in rows(p)]
pins={'PT019-R12-SUPPLY.zip':'f52ce7ebe047663e95c8e55f42464e2dc9e26ec58c911622d6c36af3dd25877c','PT019-M2-SWEEP-LIST.zip':'99844875a0b46c231b28a26701472028070ad560f41d3ffc58b6c9ac033e4ba9','PT019-R10-SUPPLY.zip':'a46051e7b6a6981efaf3403be695ce229dc29e82aeea291368cb94c79ff9c26c','PT019-R11-SUPPLY.zip':'8c8bec0792dc25535acc15de1142b90dcf4e9c1c66443339bf69e5faff64156d','frozen/chain6_v10.py':'33ab17e79e666543dcdce9a5928b38540bc546a7b74b5d80d7006d7f38bf7f60','frozen/zrd4.py':'175ab6d45257922590160a70de06611383521a2e751257f644c62843d40b3011','frozen/plane7.py':'6f9d792d68e634c9c48a4bc64dbd31316f45a1d3fef5342e4cbe4b6011034c1c','frozen/family_height_layers.tsv':'749cf690d42754dc02dec6e90fae6180e02510768c5576b9273720674e43c605'}
for n,s in pins.items():assert h(ins/n)==s,(n,h(ins/n))
tab('source_pins','member|sha256',pins.items())
with ZipFile(ins/'PT019-M2-SWEEP-LIST.zip') as z:
 text=z.read(next(n for n in z.namelist() if n.endswith('LIST.md'))).decode()
 sel=[[v.strip() for v in l.strip('|').split('|')] for l in text.splitlines() if re.match(r'\| S0(59|6[0-5]) \|',l)]
 assert len(sel)==7;tab('frozen_rows','id|row|item|status',sel)
with tempfile.TemporaryDirectory(prefix='pt019-r13-') as td:
 temp=Path(td);ds={}
 for k in (10,11,12):
  d=temp/str(k);d.mkdir();ds[k]=d
  with ZipFile(ins/f'PT019-R{k:02}-SUPPLY.zip') as z:assert z.testzip() is None;z.extractall(d)
 q=ds[12];prev=ds[10];old=ds[11];cmp=prev/'q211/cmp211.py';q224=q/'q224';q229=q/'q229';q230=q/'q230';p=q/'q231/a02';q233=q/'q233'
 checks=[];summ=[]
 def manifest(f,res,label,selfnote=False):
  count=collections.Counter()
  for l in f.read_text().splitlines():
   if not l.strip():continue
   ex,n=l.split(maxsplit=1);n=n.removeprefix('*').removeprefix('./')
   if selfnote and n=='SHA256SUMS' and ex==sha(b''):
    act=h(f);status='KNOWN_SELF_ENTRY_ERRATUM';assert act!=ex
   else:
    pp=res(n)
    if pp is None or not pp.is_file():act='';status='NOT_SUPPLIED'
    else:act=h(pp);status='PASS' if ex==act else 'MISMATCH'
   checks.append((label,n,ex,act,status));count[status]+=1
  summ.append((label,sum(count.values()),count['PASS'],count['NOT_SUPPLIED'],count['KNOWN_SELF_ENTRY_ERRATUM'],count['MISMATCH']))
 manifest(q/'SHA256SUMS.txt',lambda n:q/n,'R12 supply')
 for rel in ('q224','q229','q230','q231/a02','q233'):
  f=q/rel;manifest(f/'SHA256SUMS',lambda n,f=f:f/n,rel)
 for nm in ('TABLES-RUN1.sha256','TABLES-RUN2.sha256'):
  manifest(q230/nm,lambda n:q230/n,nm)
 def cross227(n):
  if n.startswith('q225/'):
   fn=Path(n).name
   return old/'q225/a02'/('HESPER-VERIFY.md' if fn=='HESPER-VERIFY.md' else 'pack/'+fn)
  if n.startswith('q226/'):return prev/'q226/a05'/Path(n).name
  if n.startswith('q228/'):return q/'q228/a05'/Path(n).name
  return q/n
 manifest(q/'q227/SHA256SUMS',cross227,'Q227 cross-directory',True)
 def cross231(n):
  for pp in (old/'q225/a02/pack'/n,prev/'q226/a05'/n,q/'q227/a00'/n,q230/n,q/'q231'/n):
   if pp.is_file():return pp
 manifest(q/'q231/SHA256SUMS',cross231,'Q231 cross-directory')
 for qn in ('q234','q247'):
  zp=q/qn/('PT019-Q'+qn[1:]+'.zip');dd=temp/qn;dd.mkdir()
  with ZipFile(zp) as z:assert z.testzip() is None;z.extractall(dd)
  manifest(dd/'SHA256SUMS',lambda n,dd=dd:dd/n,qn+' ZIP')
  for zp2 in dd.glob('*.zip'):
   d2=temp/zp2.stem;d2.mkdir()
   with ZipFile(zp2) as z:assert z.testzip() is None;z.extractall(d2)
   manifest(d2/'SHA256SUMS',lambda n,d2=d2:d2/n,zp2.name)
   scattered=p if 'Q231' in zp2.name else q233
   assert all(h(f)==h(scattered/f.name) for f in d2.iterdir() if f.is_file())
  if qn=='q234':assert (dd/'PT019-Q234.md').read_bytes()==(q/qn/'PT019-Q234.md').read_bytes()
  else:assert (dd/'PT019-Q247-CARD.md').read_bytes()==(q/qn/'PT019-Q247-CARD.md').read_bytes()
 for rel in ('q231/a02','q233'):
  dd=q/rel;zp=next(dd.glob('*.zip'));d2=temp/(rel.replace('/','_')+'_separate');d2.mkdir()
  with ZipFile(zp) as z:assert z.testzip() is None;z.extractall(d2)
  manifest(d2/'SHA256SUMS',lambda n,d2=d2:d2/n,rel+' separate ZIP')
  assert all(h(f)==h(dd/f.name) for f in d2.iterdir() if f.is_file())
 assert all(r[-1]!='MISMATCH' for r in checks),[r for r in checks if r[-1]=='MISMATCH']
 assert len([r for r in checks if r[-1]=='NOT_SUPPLIED'])==5
 tab('manifest_verification','manifest|member|expected|actual|status',checks)
 tab('manifest_summary','manifest|entries|pass|missing|known_erratum|mismatch',summ)
 # S059: CP02 frozen predecessor re-indexed; do not claim reconstructing missing Q223 table bytes.
 raw=rows(ins/'frozen/family_height_layers.tsv');assert len(raw)==18
 recon=[]
 for conf,N in [('CL6v10','6'),('CL7v4','7'),('CL7v6-lr7','7')]:
  sub=[r for r in raw if r['N']==N];assert len(sub)==(7 if N=='6' else 11)
  for r in sub:
   rr=int(r['r']);recv=('C3 next rank' if rr>2 else ('certify2' if N=='6' else ('R7 or LR2-SQ' if conf=='CL7v4' else 'LR7 or LR2-SQ')))
   recon.append([conf,*[r[k] for k in raw[0]],recv,'CP02 conditional; not Q223 raw row'])
 assert len(recon)==29
 p3=next(r for r in raw if (r['N'],r['dim_L'],r['r'])==('7','1','3'))
 p2=next(r for r in raw if (r['N'],r['dim_L'],r['r'])==('7','1','2'))
 assert p3['rank2_raw_w_bits_if_next_or_endpoint']=='2783' and p2['A_bits']=='1391'
 tab('S059_CP02_reindex','config|'+'|'.join(raw[0])+'|receiver|scope',recon)
 # Q224/Q230 actual original analysis over archived inputs. No full-dispatch rerun.
 replays=[]
 h224=temp/'hash224.py';h224.write_text((q224/'hash224.py').read_text().replace('/tmp/pt019a/02-m2/q029/q211/cmp211.py',str(cmp)))
 for lane in ('h1','h2'):
  for tool,f,argv,ref in [
    ('hash224',h224,[q224/'runs'/lane],q224/f'hash224_{lane}.txt'),
    ('hash230',q230/'hash230.py',[q230/'runs'/lane,cmp],q230/f'hash230_{lane}.txt')]:
   r,e=run(f,argv);assert not e and r==ref.read_bytes(),(tool,lane)
   (out/f'{tool}_{lane}.txt').write_bytes(r);replays.append((tool,lane,len(r.splitlines())-1,sha(r),'EXACT'))
  rd=temp/('run230_'+lane);shutil.copytree(q230/'runs'/lane,rd)
  r,e=run(q230/'sum230.py',[rd,q224/'runs/h1/q',cmp]);assert not e and r==(q230/f'sum230_{lane}.txt').read_bytes()
  ts=sorted(Path(str(rd)+'.tables').glob('*.tsv'));assert len(ts)==10
  for t in ts:assert t.read_bytes()==(q230/'tables'/t.name).read_bytes()
  (out/f'sum230_{lane}.txt').write_bytes(r);replays.append(('sum230',lane,10,sha(r),'EXACT'))
 # S060/61: verify every archived Q224 certificate in q and r; compare old input sequence and gate.
 fp_rows=[];cert_counts=[];timings=[];stricts=[]
 for lane in ('h1','h2'):
  rd=q224/'runs'/lane
  for job,n,nh,neq,ndiff in [('edge',1852,838,1791,826),('replay45',19,5,19,5)]:
   f=rd/'q'/f'{job}.r7.tsv';rr=r7(f);ro=r7(old/'q221/runs/h1/r/v6'/f'{job}.r7.tsv')
   assert len(rr)==len(ro)==n and [v[:3] for v in rr]==[v[:3] for v in ro]
   hit=eq=diff=0;hist=collections.Counter();missb=0
   for i,(r,r0) in enumerate(zip(rr,ro),1):
    u,A,x,a,D=r;assert tuple(sum(a*b for a,b in zip(row,x)) for row in A)==u and closed(u,a,D)
    assert closed(r0[0],r0[3],r0[4])
    ishit=all(v%7 for v in u);k=next((j for j,v in enumerate(u,1) if v%7==0),6);hist[k]+=1;hit+=ishit
    if ishit:assert (a,D)==(1,7)
    else:missb+=any(closed(u,z,7) for z in (1,2,3))
    m=margin(u,a,D);eq+=(m==0);diff+=(r[3:]!=r0[3:])
    if m>0:stricts.append((lane,job,i,repr(u),a,D,m))
    if r[3:]!=r0[3:]:assert ishit
   assert (hit,eq,diff,missb)==(nh,neq,ndiff,0)
   c=json.loads((rd/'q'/f'{job}.cnt.json').read_text());fp=c['fp1'];co=c['counts']
   assert fp['calls']==n and fp['hit']==nh and fp['miss']==n-nh==co['lr7ip.solve']==co['lr7ip.solve status OK']
   assert fp['gate_mod']==fp['gate_cmp']==sum(k*v for k,v in hist.items())
   assert all(fp.get('gate_k'+str(k),0)==hist[k] for k in range(1,7))
   assert (fp['acc_mul'],fp['acc_mod'],fp['acc_sub'],fp['acc_cmp'])==tuple(nh*v for v in (18,12,6,14))
   assert co.get('plane7.family_prep',0)==co.get('plane7.r7_read',0)==co.get('plane7._CACHE_at_exit',0)==0
   fp_rows.append((lane,job,n,hit,n-hit,eq,n-eq,diff,fp['gate_mod'],repr(sorted(hist.items())),'PASS'))
   cert_counts.append((lane,'q/'+job+'.r7.tsv',n,'closed+Ax+gate'))
  for e in (55,60,100):
   c=json.loads((rd/'q'/f'xs0_{e}.cnt.json').read_text());fp=c['fp1'];assert fp['calls']==1 and fp['miss']==1 and fp['gate_k4']==1 and c['counts']['lr7ip.solve']==1
   assert (rd/'q'/f'xs0_{e}.txt').read_bytes()==(old/'q221/runs/h1/r/v6'/f'xs0_{e}.txt').read_bytes()
  n1=n2=0
  for f in sorted((rd/'r').glob('*.r7.tsv')):
   rr=r7(f)
   for u,A,x,a,D in rr:assert closed(u,a,D) and tuple(sum(a*b for a,b in zip(row,x)) for row in A)==u
   n1+=len(rr);cert_counts.append((lane,'r/'+f.name,len(rr),'closed+Ax'))
  for f in sorted((rd/'r').glob('*.tsv')):
   if f.name.endswith(('.r7.tsv','.fam.tsv')):continue
   ct=0
   for r in rows(f):
    if r.get('status')=='ok':
     assert closed(ast.literal_eval(r['u']),int(r['a']),int(r['D']));ct+=1
   n2+=ct;cert_counts.append((lane,'r/'+f.name,ct,'closed'))
  assert (n1,n2)==(1969,108)
  l=next(l for l in (q224/f'time224_{lane}.txt').read_text().splitlines() if l.startswith('edge '))
  vals=[F(x) for x in re.findall(r'\d+\.\d+|\d+',l.split('|')[1])]
  new=vals[0];oldtime=F('265.670' if lane=='h1' else '262.656');assert new==F('143.212' if lane=='h1' else '144.065')
  timings.append((lane,str(oldtime),str(new),str((oldtime-new)/oldtime),'historical not rerun'))
 assert len(stricts)==122 and sum(x[2] for x in cert_counts)==7896
 tab('S060_FP1_gate','lane|job|rows|hit|miss|eq|strict|changed|gate_mod|histogram|status',fp_rows)
 tab('S060_closed_receipts','lane|file|certs|check',cert_counts)
 tab('S060_time','lane|old_s_exact|new_s_exact|fraction_saved|scope',timings)
 tab('S061_strict_certificates','lane|job|row|u|a|D|min_margin',stricts)
 # S062 local function replay; exact source bodies, not swap218 full dispatch. Archive actual stdout.
 mirror=temp/'mirror'
 for dest,source in [('q218',prev/'q218'),('q224',q224),('q229',q229)]:shutil.copytree(source,mirror/dest)
 for source,dest in [(ins/'frozen/plane7.py',mirror/'q132/cl7chain_v4/plane7.py'),(prev/'q219/lr7ip.py',mirror/'q214/a02/lr7ip.py')]:
  dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(source,dest)
 for lane in ('h1','h2'):
  f=q229/'runs'/lane/'SHA.txt';rs=f.read_bytes().splitlines(keepends=True)
  assert sha(b''.join(rs[:2]))==rs[2].decode().split()[1]=='576d380611cb430ee0e142afab678876da26a982ad6bf61536fb3994e6c84a16'
  for l in rs[:2]:
   ex,n=l.decode().split();assert h(q229/'runs'/lane/n)==ex
 rr=[];ee=[]
 for i in range(2):
  r,e=run(here/'local229.py',[mirror,'test']);assert b'== SUMMARY 11/11 PASS' in r;rr.append(r);ee.append(e)
 assert rr[0]==rr[1] and ee[0]==ee[1]
 orig=(q229/'runs/h1/test229.out').read_bytes();assert orig==(q229/'runs/h2/test229.out').read_bytes()
 assert rr[0].splitlines()[1:]==orig.splitlines()[1:]
 (out/'S062_local229_stdout.txt').write_bytes(rr[0]);(out/'S062_local229_stderr.txt').write_bytes(ee[0])
 replays.append(('test229 local','two runs',11,sha(rr[0]),'only interpreter line differs'))
 r,e=run(here/'local229.py',[mirror,'selftest']);assert r+e==(q224/'selftest224.txt').read_bytes()
 (out/'S060_FP1_selftest.txt').write_bytes(r+e)
 # S063: integer Hadamard envelope & source-count recheck on historical aggregated probe records.
 env_rows=[];tot=0
 for r in rows(q230/'tables/T2_hadamard_envelope.tsv'):
  k,m=map(int,re.findall(r'\d+',r['k m']));s=int(r['s_max']);n=int(r['gso_calls'])
  log=[(m**j-1).bit_length() for j in range(1,k+1)];env=[2*j*s+L for j,L in enumerate(log,1)]
  assert log==list(map(int,r['ceil(j log2 m) j=1..k'].split(',')))
  assert env==list(map(int,r['env_j at s_max (2js+ceil(j log2 m))'].split(',')))
  assert all(v<=w for v,w in zip(map(int,r['max bitlen d_j measured'].split(',')),env))
  assert int(r['violations (per-call s)'])==0
  tot+=n;env_rows.append((r['run'],r['slot'],k,m,s,n,repr(env),r['max bitlen d_j measured'],r['min slack (per-call)'],'PASS'))
 assert tot==2060
 tab('S063_GSO_envelopes','run|slot|k|m|s|calls|env|observed|slack|result',env_rows)
 core=[]
 for r in rows(q230/'tables/T7_lr7ip_gso_fraction_calls.tsv'):
  d=int(r['d']);n=int(r['gso calls traced']);new=d*(2*d*d+2*d)+(2*d*d+4*d+1)*math.comb(d,2);oldcnt=new-d*math.comb(d,2)
  assert int(r['core ops (_add+_sub+_mul+_div) min'])==int(r['max'])==new
  assert int(r['measured - k225'])==new-oldcnt
  core.append((d,n,new,oldcnt,new-oldcnt,'PASS'))
 tab('S063_LR7_GSO_core','d|calls|new|old|delta|status',core)
 # S064 exact generators and independently recompute K5 sums and K6 b-substitution plus interface/accept.
 for tool,ff,argv,ref in [('k231',p/'k231.py',[],p/'k231.out'),('k233',q233/'k233.py',[temp/'repo'],q233/'k233.out')]:
  if tool=='k233':
   for nm,rel in [('chain6_v10.py','02-m2/q029/q178/chain6_v10.py'),('zrd4.py','02-m2/q029/srczip/Q058/A/q058/zrd4.py')]:
    dest=argv[0]/rel;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ins/'frozen'/nm,dest)
  r,e=run(ff,argv);r2,e2=run(ff,argv);assert not e and not e2 and r==r2==ref.read_bytes()
  (out/f'{tool}_replay.txt').write_bytes(r);replays.append((tool,'two runs',len(r.splitlines()),sha(r),'EXACT'))
 # GA independently check exact R0 and leading minors; Q234 signed rank-2 corrected round bound.
 txt=(p/'k231.out').read_text();ga=[]
 for match in re.finditer(r'k=(\d+) m=(\d+) s=(\d+) R0=(\d+) env=(\[[^\]]+\])',txt):
  k,m,s,R0=map(int,match.groups()[:4]);assert R0==2*s+(m-1).bit_length()
  env=[2*j*s+(m**j-1).bit_length() for j in range(1,k+1)];assert env==ast.literal_eval(match[5])
  ga.append((k,m,s,R0,repr(env),1+(100*R0+157)//158 if k==2 else '-',2+(100*R0+157)//158 if k==2 else '-','PASS'))
 assert len(ga)==5;tab('S064_GA','k|m|s|R0|env|Q234_swap_bound|Q234_round_bound|result',ga)
 def poly(st):
  pp={}
  for term in st.strip().split(' + '):
   mt=re.fullmatch(r'(\d+)(?:\*[Xbh]\^(\d+))?',term);assert mt,term;pp[int(mt[2] or 0)]=int(mt[1])
  return pp
 def add(*ps):return {i:sum(p.get(i,0) for p in ps) for i in range(max([max(p,default=0) for p in ps],default=0)+1)}
 def scale(n,p):return {i:n*v for i,v in p.items()}
 def mul(p,q):return {i:sum(v*q.get(i-j,0) for j,v in p.items()) for i in range(max(p)+max(q)+1)}
 def subst(p,c,e):return {i:sum(v*math.comb(j,i)*c**i*e**(j-i) for j,v in p.items() if j>=i) for i in range(max(p)+1)}
 def C(n):return {0:n}
 def A(w):return add(w,C(1))
 def M(w,v=None):return mul(A(w),A(w if v is None else v))
 def div(w,v):return mul(add(w,C(2)),A(v))
 def G(w,model):
  return mul(add(scale(5,w),C(6)),A(w)) if model=='C2' else mul(add(scale(2,w),C(1)),M(w))
 def itf(h,k,u,model):
  return add(scale(24,A(h)),scale(30,M(h)),scale(30,A(add(scale(2,h),C(2)))),G(k,model),scale(12,M(h,k)),scale(18,A(u)))
 def ok(wa,wu):return add(scale(18,M(wa,wu)),scale(12,div(add(wa,wu),wa)),scale(6,A(wa)),scale(14,A(add(wa,C(3)))))
 def equal(x,y):return all(x.get(i,0)==y.get(i,0) for i in set(x)|set(y))
 K={};K6={};K6h={};co=[];hvals=[];m=None;dim=None;stage=None
 for l in txt.splitlines():
  mm=re.match(r'== (K5|K6h|K6) model (C2|V2)',l)
  if mm:stage,m=mm.groups();K.setdefault(m,{});continue
  mm=re.match(r'  (search|interface|accept|box|congruence|TOTAL\(solve\))\s+deg \d+: (.*)',l)
  if mm and stage=='K5':K[m][mm[1]]=poly(mm[2]);continue
  mm=re.match(r'  d=(\d+)  C_d\^LR7\(b\) deg \d+: (.*)',l)
  if mm and stage=='K6':dim=int(mm[1]);K6[m,dim]={'C':poly(mm[2])};continue
  if l.startswith('       interface part: '):K6[m,dim]['I']=poly(l.split(': ',1)[1]);continue
  if l.startswith('       coeffmax(L_d, C_d^LR7): '):K6[m,dim]['max']=poly(l.split(': ',1)[1].split('   [')[0]);continue
  mm=re.match(r'  C_d\^LR7\(h\) deg \d+: (.*)',l)
  if mm:K6h[m]=poly(mm[1]);continue
  mm=re.match(r'  dim (\d+)  h=(\d+)  C_d\^LR7 <= (\d+)',l)
  if mm:hvals.append((m,*map(int,mm.groups())))
 ldtext=(q230/'ld230.out').read_text();lds={};dim=0
 def ldpoly(st):return poly(re.sub(r'\*b(?!\^)', '*b^1',st))
 for l in ldtext.splitlines():
  mm=re.match(r'd=(\d+)  a=',l)
  if mm:dim=int(mm[1])
  if l.startswith('   L_d (CP04 native'):lds['V2',dim]=ldpoly(l.split(':  ',1)[1])
  if l.startswith('   L_d^C2 '):lds['C2',dim]=ldpoly(l.split(':  ',1)[1])
 for model,cols in K.items():
  total=cols['TOTAL(solve)'];new=add(*(cols[c] for c in ('search','interface','accept','box','congruence')))
  assert equal(new,total)
  for i in range(max(total)+1):co.append((model,'K5','all',i,new.get(i,0),total.get(i,0),'PASS'))
  for d,(ha,off) in enumerate([(1391,1392),(1123,1124),(1062,1063),(20,21),(20,21)],1):
   u={0:1,1:1};kx={0:1+off,1:1}
   ic=itf(C(ha),kx,u,model);nc=add(subst(total,1,1),ic,scale(2,ok({0:4,1:1},u)))
   assert equal(ic,K6[model,d]['I']) and equal(nc,K6[model,d]['C'])
   oldld=lds[model,d];mx={i:max(nc.get(i,0),oldld.get(i,0)) for i in set(nc)|set(oldld)}
   assert equal(mx,K6[model,d]['max']) and equal(mx,nc)
   for i in range(max(nc)+1):co.append((model,'K6',d,i,nc.get(i,0),K6[model,d]['C'].get(i,0),'PASS'))
  u={0:7,1:2};newh=add(subst(total,2,7),itf({0:0,1:1},{0:6,1:1},u,model),scale(2,ok({0:10,1:2},u)))
  assert equal(newh,K6h[model])
  for i in range(max(newh)+1):co.append((model,'K6h','all',i,newh.get(i,0),K6h[model].get(i,0),'PASS'))
 for model,dim,hv,v in hvals:assert sum(c*hv**i for i,c in K6h[model].items())==v
 tab('S064_K5_K6','model|stage|dim|coefficient|independent|printed|status',co)
 tab('S064_K6h_values','model|dim|h|value',hvals)
 # S065: independently sum the Q236-S3 archived receipt groups, not a new B5/B7 full call replay.
 g=[('B5','chain6',3,11,264),('B5','chain6',2,11,106),('B5','chain6b',3,7,194),('B5','chain6b',2,9,88),('B5','zr7',3,391,8917),('B5','zr7',2,249,2094),('B7','chain6s',3,12,230),('B7','chain6s',2,24,140)]
 receipt=(temp/'q247/PT019-Q236-S3.md').read_text()
 gr=[];tt={}
 for slot,job,m,n,ng in g:
  assert f'{ng}' in receipt
  pairs=math.comb(m,2);D1=D2=ng*pairs
  gr.append((slot,job,m,n,ng,pairs,D1,D2,'receipt recomputation'))
  prevt=tt.get(slot,[0,0,0,0]);tt[slot]=[a+b for a,b in zip(prevt,(n,ng,D1,D2))]
 assert tt=={'B5':[678,11663,30413,30413],'B7':[36,370,830,830]}
 tab('S065_GSO_construction','slot|job|rank|calls|gso|pairs|D1|D2|scope',gr)
 tab('S065_totals','slot|calls|gso|D1|D2',[(k,*v) for k,v in tt.items()])
 tab('replay_verification','program|run|records|sha|status',replays)
 print('manifest',sum(x[1] for x in summ),'PASS',sum(x[2] for x in summ),'missing',sum(x[3] for x in summ),'known_erratum',sum(x[4] for x in summ))
 print('S059 rows',len(recon),'historical precursor, not Q223 raw')
 print('S060/61 certs',sum(x[2] for x in cert_counts),'strict',len(stricts))
 print('S062 11/11; S063 aggregate GSO',tot,'; S064 coefficient checks',len(co),'; S065',tt)
 print('result files',len(list(out.iterdir())))
