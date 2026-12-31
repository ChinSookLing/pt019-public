#!/usr/bin/env python3
"""R17: read-only archive/certificate audit, no solver execution or proof signing."""
import argparse, csv, hashlib, io, json, math, re, subprocess, sys, tempfile
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path, PurePosixPath
from zipfile import ZipFile
P=Path(__file__).resolve().parent
I=P/'inputs'
H=lambda b:hashlib.sha256(b).hexdigest()
assert __debug__
pa=argparse.ArgumentParser();pa.add_argument('--archive-root',type=Path,default=Path('/mnt/data'));pa.add_argument('--out',type=Path,required=True);args=pa.parse_args();O=args.out;O.mkdir(parents=True,exist_ok=True)
def table(name,header,rows):
 with (O/name).open('w',encoding='utf8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header);w.writerows(rows)
def readrows(b):return list(csv.DictReader(io.StringIO(b.decode()),delimiter='\t'))
checks=[]
# Verify all received R15 outer manifest entries and match the selected scatter copies.
sb=(I/'PT019-R15-SUPPLY.zip').read_bytes();assert H(sb)=='746c904a67bd8f054e0e381cc05c15af03f25d9f8caf04e6a3e53673dd8eb167'
with ZipFile(io.BytesIO(sb)) as z:
 assert z.testzip() is None
 sf={str(PurePosixPath(k)):z.read(k) for k in z.namelist() if not k.endswith('/')}
 mf=next(k for k in sf if PurePosixPath(k).name=='SHA256SUMS.txt');base=PurePosixPath(mf).parent;seen=set()
 for l in sf[mf].decode().splitlines():
  if not l.strip():continue
  h,k=l.split(maxsplit=1);k=str(base/PurePosixPath(k.lstrip('*')));v=sf[k];got=H(v);assert h==got and k not in seen;seen.add(k);checks.append(('R15-SUPPLY',k,h,got,'PASS'))
  if any(x in PurePosixPath(k).parts for x in ('q253','q254','q255')):
   rel=PurePosixPath(k).relative_to(base);assert (I/rel).read_bytes()==v,(k,rel)
 assert len(seen)==56 and seen==set(sf)-{mf}
def archive(name,b,expected=None,count=None):
 if expected:assert H(b)==expected,(name,H(b),expected)
 with ZipFile(io.BytesIO(b)) as z:
  assert z.testzip() is None,name
  fs={n:z.read(n) for n in z.namelist() if not n.endswith('/')}
  assert len(fs)==sum(not n.endswith('/') for n in z.namelist())
  m=[n for n in fs if PurePosixPath(n).name=='SHA256SUMS'];assert len(m)==1,(name,m)
  m=m[0];base=PurePosixPath(m).parent;seen=set()
  for l in fs[m].decode().splitlines():
   if not l.strip():continue
   h,k=l.split(maxsplit=1);k=str(base/PurePosixPath(k.lstrip('*')));assert k not in seen and k!=m;seen.add(k)
   got=H(fs[k]);assert h==got,(name,k,h,got);checks.append((name,k,h,got,'PASS'))
  assert seen==set(fs)-{m},(name,seen^set(fs))
  if count is not None:assert len(seen)==count,(name,len(seen),count)
  return {str(PurePosixPath(k).relative_to(base)):v for k,v in fs.items()},len(seen)
# Exact supplied card and receipt bytes, not inferred from the card filename.
archives=[]
def checkarc(name,b,pin=None,count=None):
 fs,n=archive(name,b,pin,count);archives.append((name,H(b),n));return fs
q253=checkarc('Q253',(I/'q253/PT019-Q253.zip').read_bytes(),'cc408db21911dce5bbccac976dfdf0a82ebec60d92a8822b6980707c01bd244e',1)
q254=checkarc('Q254',(I/'q254/PT019-Q254.zip').read_bytes(),'9cdf64cc4d6a6ddde0691254b6f59645be3d68c1d357db295e95fbbbcdb8eacb',1)
q255=checkarc('Q255',(I/'q255/PT019-Q255.zip').read_bytes(),'ff8a9825bb4b88f98869bef528a3ea5b9b8d985f6f5e0448837c00dbdf72987d',19)
r2=checkarc('Q254-R2',(I/'q254/a00/PT019-Q254-R2-REPLAY.zip').read_bytes(),'fa7d34859fa59ed07ad577dd49194eb19ca96c514768a2f8c8b2d5c5ba30179e',19)
for name,fs in [('q253',q253),('q254',q254),('q255',q255)]:
 for k,v in fs.items():
  p=I/name/k
  if p.is_file():assert p.read_bytes()==v,(name,k)
mc4=checkarc('MC4',q255['PT019-M2-CLOSE-MC4.zip'],'c60c8fdb65d5465ba0a90b2b96cbb6e83925015cf9be9bcdc6b5e6e5ea1e4c09',11)
mc1=checkarc('MC1',mc4['inputs/PT019-M2-CLOSE-MC1.zip'],'fb0ffd8c1d3cbbd6ef26f97ec29a6b8e6f3a863b79fd249fe6f6a81866e3be00',56)
mc2=checkarc('MC2',mc4['inputs/PT019-M2-CLOSE-MC2.zip'],'2220088a18d2bd1b13195b3699f10db548091197b106fe04f5273bad45d12d67',27)
mc3=checkarc('MC3',mc4['inputs/PT019-M2-CLOSE-MC3.zip'],'74dc4dabdc262690de6e86e127037b409f0dab4dddfe48869741ad9d74ccb86f',6)
supply=checkarc('MC-SUPPLY',mc4['inputs/PT019-GPTC-MC-SUPPLY.zip'],'4f1b70645bb0a2aa2f4a38523925698e6c30a0ce441aa36c3af9dacf2eeb0269',10)
assert supply['PT019-Q253-CARD.md']==q253['PT019-Q253-CARD.md']
assert supply['PT019-Q254-A00.md']==(I/'q254/a00/PT019-Q254-A00.md').read_bytes()
assert H(supply['PT019-Q254-A00.md'])=='88a88e40063ba7c4d0da785bc290d5a9c636fef02c23437a725ed950a66832dd'
assert H(q255['hesper-receipt/runner/run254_fixed.py'])=='b8a5319b82b12b531b1cfa19fa89bed1faa095951ea13701af2e29dfe2e3743f'
assert H(r2['replay254.py']).startswith('cdf47795')
# Original deterministic MC4 and MC1 postprocessors, in isolated temporary copies.
rebuild=[]
with tempfile.TemporaryDirectory() as t:
 t=Path(t)
 for name,b,files in [('MC4',q255['PT019-M2-CLOSE-MC4.zip'],['archive_verification.tsv','manifest_verification.tsv','receipt_index.tsv']),('MC1',mc4['inputs/PT019-M2-CLOSE-MC1.zip'],['source_pins.tsv','witness_summary.tsv'])]:
  d=t/name;d.mkdir();ZipFile(io.BytesIO(b)).extractall(d)
  original={k:(d/'result'/k).read_bytes() for k in files}
  script='verify.py' if name=='MC4' else 'summarize.py'
  cp=subprocess.run([sys.executable,'-I','-B',str(d/script)],capture_output=True,check=True)
  for k in files:
   v=(d/'result'/k).read_bytes();assert v==original[k],(name,k);rebuild.append((name,k,H(v),'PASS'))
# Q254 166 certificates, independently checking all residues (not a dispatch rerun).
cert=[]
def closed(n,u,a,d):
 assert len(u)==n-1 and u==sorted(set(u)) and math.gcd(*u)==1 and 0<a<d
 delta=min(n*min((a*w)%d,(-a*w)%d)-d for w in u);assert delta>=0
 return delta
for n,prefix in [(7,'cl7'),(6,'cl6-final')]:
 assert r2[f'result/{prefix}-1.out']==r2[f'result/{prefix}-2.out']
 assert r2[f'result/{prefix}-1.err']==r2[f'result/{prefix}-2.err']
 for run in (1,2):
  data=[json.loads(l) for l in r2[f'result/{prefix}-{run}.out'].decode().splitlines()]
  rows=[r for r in data if r[0]=='dispatch'];summary=next(r[1] for r in data if r[0]=='summary');assert len(rows)==summary['closed']==(70 if n==7 else 13)
  eq=0;big=0
  for j,r in enumerate(rows,1):
   if n==7:_,src,u,dim,ranks,how,a,d,e=r
   else:_,u,dim,how,a,d,e=r
   delta=closed(n,u,a,d);assert e==(delta==0);eq+=e;big+=max(u)>=2**32
   cert.append(('Q254-R2',n,run,j,dim,how,','.join(map(str,u)),a,d,delta,int(e),'PASS'))
  assert eq==summary['equality'] and big==summary['beyond_U32']
  if n==7:
   ranks=Counter((r[3],x) for r in rows for x in r[4]);assert [[d,r,k] for (d,r),k in sorted(ranks.items())]==next(r[1] for r in data if r[0]=='ranks')
assert len(cert)==166
# MC1 integer state and saturation recheck on both recorded rounds.
def det(A):
 A=[list(map(Fraction,row)) for row in A];v=Fraction(1)
 for j in range(len(A)):
  p=next((i for i in range(j,len(A)) if A[i][j]),None)
  if p is None:return 0
  if p!=j:A[j],A[p]=A[p],A[j];v=-v
  q=A[j][j];v*=q
  for i in range(j+1,len(A)):
   c=A[i][j]/q;A[i]=[x-c*y for x,y in zip(A[i],A[j])]
 assert v.denominator==1;return int(v)
states=[];paths=[]
for run in (1,2):
 records=[]
 for n in (6,7):
  assert mc1[f'result/replay{n}-1.json']==mc1[f'result/replay{n}-2.json']
  assert mc1[f'result/replay{n}-1.err']==mc1[f'result/replay{n}-2.err']
  records.extend(json.loads(mc1[f'result/replay{n}-{run}.json']))
 assert len(records)==19 and len({tuple(r['u']) for r in records})==19
 assert {(r['N'],r['dim']) for r in records}=={(n,d) for n in (6,7) for d in range(1,n-1)}
 assert sum(r['eq'] for r in records)==5
 assert sum(len(r['rank_path'])-1 for r in records)==17
 for j,r in enumerate(records,1):
  n,u,a,d=r['N'],r['u'],r['a'],r['D'];delta=closed(n,u,a,d);assert delta==r['margin'] and (delta==0)==r['eq']
  cert.append(('MC1',n,run,j,r['dim'],r['how'],','.join(map(str,u)),a,d,delta,int(r['eq']),'PASS'))
  rank=[]
  for k,s in enumerate(r['states'],1):
   A,x,R=s['A'],s['x'],s['r'];assert len(A)==n-1 and len(x)==R and all(len(v)==R and any(v) for v in A)
   assert math.gcd(*x)==1 and [sum(a*b for a,b in zip(v,x)) for v in A]==u
   g=math.gcd(*(det([A[i] for i in ix]) for ix in combinations(range(n-1),R)));assert g==s['maximal_minor_gcd']==1
   if not rank or rank[-1]!=R:rank.append(R)
   states.append((n,run,j,k,s['site'],R,g,'PASS'))
  assert rank==r['rank_path'] and all(a==b+1 for a,b in zip(rank,rank[1:]));assert r['drop']==int(r['dim']==n-2)
  paths.append((run,n,j,r['dim'],r['how'],','.join(map(str,rank)),len(rank)-1,'PASS'))
assert len(cert)==204
# Boundary: same exact u/a/D through both interpreter versions; default exceptions are NOT returns.
boundary=[];all_boundary=[]
for name,fs,paths_ in [('MC2',mc2,['result/probe-default.json','result/probe-default-2.json','result/probe-unlimited-1.json','result/probe-unlimited-2.json']),('Q255',q255,['hesper-receipt/boundary/default-1.json','hesper-receipt/boundary/default-2.json','hesper-receipt/boundary/unlimited-1.json','hesper-receipt/boundary/unlimited-2.json'])]:
 for path in paths_:
  r=json.loads(fs[path]);u=[int(v,16) for v in r['u_hex']];c=r['certify_returns'][0];a,d=int(c['a_hex'],16),int(c['D_hex'],16);delta=closed(7,u,a,d);assert delta==int(c['margin_hex'],16)>0
  x=[int(v,16) for v in c['x_hex']];assert math.gcd(*x)==1 and [sum(a*b for a,b in zip(v,x)) for v in c['A']]==u
  assert r['debug'] and r['isolated'] and max(w.bit_length() for w in u)==14510
  if r['digit_limit']==4300:assert r['status']=='EXCEPTION' and r['error_type']=='ValueError' and any(f['file']=='dispatch7.py' and f['line']==47 for f in r['frames'])
  else:assert r['digit_limit']==0 and r['status']=='RETURN' and r['dim']==4 and r['how']=='LR2-SQ' and not r['eq'] and int(r['a_hex'],16)==a and int(r['D_hex'],16)==d
  all_boundary.append((u,a,d,delta));boundary.append((name,path,r['python'],r['digit_limit'],r['status'],14510,H(fs[path]),H((hex(a)+'/'+hex(d)).encode()),'PASS'))
assert all(v==all_boundary[0] for v in all_boundary)
for i in (1,2):
 for ext in ('out','err'):assert q255[f'hesper-receipt/runner/fx-cl7-{i}.{ext}']==r2[f'result/cl7-{i}.{ext}']
assert H(q255['hesper-receipt/runner/fx-cl7-1.out']).startswith('205de95c')
assert len(readrows(mc3['result/admission_checks.tsv']))==7 and all(r['status']=='TEST' for r in readrows(mc3['result/admission_checks.tsv']))
table('source_archive_index.tsv',['archive','sha256','manifest_count'],archives)
table('source_manifest_verification.tsv',['archive','member','expected','actual','result'],checks)
table('original_postprocessor_rebuild.tsv',['stage','file','sha256','status'],rebuild)
table('certificate_recheck.tsv',['source','N','round','record','dim','exit','u','a','D','margin','eq','status'],cert)
table('MC1_state_recheck.tsv',['N','round','record','state','site','rank','max_minor_gcd','status'],states)
table('MC1_rank_paths.tsv',['round','N','record','dim','exit','rank_path','C3','status'],paths)
table('boundary_recheck.tsv',['source','file','python','digit_limit','status','max_u_bits','file_sha256','certificate_sha256','integer_check'],boundary)
# Frozen list + actual archived round ZIPs. Keep original decisions and latest amendments separate.
lb=(I/'PT019-M2-SWEEP-LIST.zip').read_bytes();assert H(lb)=='99844875a0b46c231b28a26701472028070ad560f41d3ffc58b6c9ac033e4ba9'
with ZipFile(io.BytesIO(lb)) as z:
 list_text=z.read(next(k for k in z.namelist() if k.endswith('PT019-M2-SWEEP-LIST.md'))).decode()
labels={}
for l in list_text.splitlines():
 if re.match(r'^\| S\d{3} \|',l):
  r=[v.strip() for v in l.strip('|').split('|')];labels[r[0]]=r[1:]
assert list(labels)==[f'S{i:03}' for i in range(1,89)]
pins=['d41a13b6dfdc9c8d499aea10c06b5c930e43b38e7d0e9c5f09c4a5b76600fb03','b097963460fbf3ecae50f9450bb85cf9f85b65cf836d28fedf1155b8304c75ce','786182b68232bcc288358e14b349356a90f4f4f8828724611f32ca3d77eebb40','3345a750809b264e852aeb133b010787451995e6faf7862c2056397cd10405e4','89d63dd42b6f5ae23b21333d574e2aa7980eeb4bffb6f219a397a1faf1bf3d4e','3d094a837ab921610b8cc08764b2362bb9fc8c4f909ab942036c138517cdcc2d','a80fb685db4b203dc8aaf9e2032f003433de024dc555518d3a9d21d44385f2d8','4d37d6b62728f1bd7fe53e9a05670175799474dacf1818f401254310ae934c73','579c627f99ef1b323eb0c54aa0bbf893b5eb726115b94a0903434b1cc1668829','4a21a9e35072904a239d1f84ab18863172b3f6070d22958fb87d5f07a12816eb','6382551a69f6d4edee8973148e2c84110ea39a42ba397e04b80da6e167c8519c','08338a681c164da595e942935656f7c7b0baf67288b7cf3629086eafbe92dfb3','8bc9cd9c18ec269af84606a6d0dde123505737793c86c8c600988ee9a60192d9','9fbb0f45a74bb45a0b37ddce1eca0c9f54a9415cf2392618d58e6f7a44799550','268ca2168f7ec61ea8c2e08c9ab2964d54bd446e66ac8627ed4fab7fe5ffcf87','1ac6a364d4e2f5ddf8bba16041fcdb8e90bb665f4fbed9116a6dd13d6cbfba02']
counts=[17,13,16,19,19,23,19,19,18,26,54,34,43,58,47,66]
start=len(checks);rounds=[];decisions={};updates=[]
for i,(pin,num) in enumerate(zip(pins,counts),1):
 rn=f'R{i:02}';name=f'PT019-M2-SWEEP-{rn}.zip';p=args.archive_root/name
 if not p.exists():p=args.archive_root/'pt019_resume'/name
 fs,n=archive(rn,p.read_bytes(),pin,num);rows=[]
 if i==12:
  # R12 uses its narrative report and CHECKPOINT, rather than a dedicated decisions TSV.
  c=fs['CHECKPOINT.md'].decode();assert all(f'S{j:03} {v}:' in c for j,v in [(56,'T'),(57,'T'),(58,'X')]);rows=[(f'S{j:03}',v,'CHECKPOINT.md / section 2') for j,v in [(56,'T'),(57,'T'),(58,'X')]]
 else:
  k=next(k for k in fs if k.endswith('sweep_decisions.tsv'))
  for r in readrows(fs[k]):
   cell=r.get('id',r.get('cell'));code=next(r[x] for x in ('recommendation','recommended_code','proposal','code') if x in r);rows.append((cell,code,k))
 for cell,code,k in rows:
  assert cell not in decisions and code in 'PTKXM';decisions[cell]=[rn,code,code,k,'']
 for k,v in fs.items():
  if k.endswith('_addendum.tsv'):
   for r in readrows(v):
    cell=r['id'];new=next((r[c] for c in ('recommended_code','proposed_code','new','new_code','recommendation') if c in r),'');assert cell in decisions
    updates.append((cell,rn,k,new,' | '.join(str(x) for x in r.values())))
    if new in 'PTKXM' and len(new)==1:
     decisions[cell][2]=new;decisions[cell][4]+=(('; ' if decisions[cell][4] else '')+rn+'/'+k)
 rounds.append((rn,rows[0][0],rows[-1][0],len(rows),pin,n,'PASS'))
assert len(decisions)==86 and len(checks)-start==491
assert Counter(v[2] for v in decisions.values())=={'P':1,'T':58,'K':19,'X':8}
decisions['S087']=['R17','K','K','sweep_decisions.tsv','Q253 pending A00, not a new math GAP']
decisions['S088']=['R17','T','T','sweep_decisions.tsv','Q254/Q255 conditional cost, no full worst-case claim']
assert set(decisions)==set(labels)
# Additional source receipt follow-ups that did not alter any code.
for cell,note in {'S001':'R01 NOTES: target set difference never executed','S004':'R03: original nine per-case files absent','S005':'R03 NOTES: Q141 count errata confirmed','S007':'R06: old poly45 source not archived','S008':'R06: Q100 per-case files not archived','S023':'R07/R08: Q222 source and cross-file manifests complete','S028':'R07/R08: Qwen 14 rows + Q222; Q217 14 paths repaired R09','S029':'R07: DeepSeek C_F5/HNF original','S035':'R09: historical Q200 matrix reproduced','S037':'R09: S2B/C/D original reruns','S038':'R09: E(n) original exact; runtime binding OPEN','S047':'R11: Q211 full original regression outputs; 22 PASS / 6 NOT FINISHED','S053':'R12: k225 original rebuild; K2/E2/Z/Phi_C2 remain','S059':'R14: Q223 five raw files and 29-row table rebuilt','S075':'R16: Q215 3.12.16 five files match; historical not new replay','S084':'Q254 card says G3 closed in its stage planning; R16 local exit invariant remains conditional; do not equate','S087':'Q253 16 entries; Q024 outside list','S088':'Q255 K1 KEEP; K2/K3/K4 retained'}.items():
 decisions[cell][4]+=(('; ' if decisions[cell][4] else '')+note)
final=Counter(v[2] for v in decisions.values());assert final=={'P':1,'T':59,'K':20,'X':8}
table('round_archive_index.tsv',['round','first','last','cells','sha256','manifest_count','status'],rounds)
table('prior_round_manifest_verification.tsv',['archive','member','expected','actual','result'],checks[start:])
table('amendment_index.tsv',['cell','round','member','code','original_row'],updates)
table('A00_88_cell_index.tsv',['cell','frozen_row','frozen_label','original_status','first_round','initial_code','final_recommendation','decision_source','later_reference'],[(c,*labels[c][:3],*decisions[c]) for c in labels])
table('final_counts.tsv',['code','count'],[(c,final[c]) for c in 'PTKXM'])
# Q253 card is a separate 16-entry request. Item 16 absent from frozen v2, never added to 88.
qrows=[]
for line in q253['PT019-Q253-CARD.md'].decode().splitlines():
 if re.match(r'^\| \d+ \|',line):qrows.append([v.strip() for v in line.strip('|').split('|')])
assert len(qrows)==16
mapping=['S001','S004','S005','S006','S010','S018','S023','S026','S034','S040','S053','S054','S073','S074','S077','OUTSIDE_V2']
table('Q253_gold_crosswalk.tsv',['Q253_item','label','card_status','source_position','v2_cell','recommendation','review_scope'],[(*r,m,decisions[m][2] if m in decisions else 'NOT_REVIEWED','A00 decides; no color change' if m in decisions else 'Outside frozen 88; refer separately, no new recommendation') for r,m in zip(qrows,mapping)])
print('R17 source manifests:',start,'prior manifests:',len(checks)-start,'postprocessor outputs:',len(rebuild),'certs:',len(cert),'MC1 states:',len(states),'boundary checks:',len(boundary),'counts:',dict(final))
