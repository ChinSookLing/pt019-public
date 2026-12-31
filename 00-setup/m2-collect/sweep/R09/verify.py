#!/usr/bin/env python3
"""PT019 R09: archived receipts, independent exact arithmetic, frozen-source local replay.
Usage: python3 -I -S -B verify.py --root /path/to/received-zips --out /tmp/r09-a
Only standard library. Originals read-only. No network. No full dispatch or S4 replay.
"""
import argparse, ast, csv, hashlib, io, itertools, math, re, subprocess, sys, tempfile
from collections import Counter, defaultdict
from fractions import Fraction as F
from pathlib import Path
from zipfile import ZipFile
ap=argparse.ArgumentParser();ap.add_argument('--root',type=Path,required=True);ap.add_argument('--out',type=Path,required=True);a=ap.parse_args();root=a.root;out=a.out;out.mkdir(parents=True,exist_ok=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
def tab(name,head,rows):
 with (out/(name+'.tsv')).open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head.split('|'));w.writerows(rows)
def rd(b):return list(csv.DictReader(io.StringIO(b.decode()),delimiter='\t'))
def zopen(b):
 z=ZipFile(io.BytesIO(b));assert z.testzip() is None;return z
pins=[];checks=[]
def pin(n,h):
 b=(root/n).read_bytes();assert sha(b)==h,(n,sha(b));pins.append((n,h,len(b)));return zopen(b)
def manifest(z,name,folder='',label=None,allow_self=False):
 label=label or name
 for ln in z.read(name).decode().splitlines():
  if not ln.strip():continue
  h,p=ln.split(maxsplit=1);p=p.removeprefix('*').removeprefix('./');member=folder+p
  actual=sha(z.read(member));status='PASS'
  if actual!=h:
   assert allow_self and member==name and h==sha(b''),(label,member,h,actual)
   status='DOCUMENTED_SELF_ENTRY'
  checks.append((label,member,h,actual,status))
 return sum(x[0]==label for x in checks)
r08=pin('PT019-R08-SUPPLY.zip','a3f5f2ef855e9ed2ad2ffafe0d9b2ffc3fe51b851b8c9e91166d2d303502aa56')
r07=pin('PT019-R07-SUPPLY.zip','1f6c585b955d095793c15bf305862fc65851b668acaab8fb84e1d692f68e1aed')
res=pin('PT019-M2-SWEEP-RESUME.zip','7b5fbd9d68422d8771b3dc31b5d0828d13e7e280c5e2e840633d211053b111c8')
assert manifest(r08,'SHA256SUMS.txt',label='R08 supply outer')==135
for p in sorted(n for n in r08.namelist() if n.endswith('/SHA256SUMS')):
 manifest(r08,p,p.rsplit('/',1)[0]+'/',label=p)
# Prior receipt names run1/run2 vs supplied hesper-h1/h2; all three hashes checked.
alias=[]
for line in r07.read('q217/a02/SHA256SUMS').decode().splitlines():
 h,p=line.split(maxsplit=1);p=p.removeprefix('./')
 if not re.fullmatch(r'run[12]/[^/]+\.out',p):continue
 run,base=p.split('/');n=run[-1];old=f'q217/a02/hesper-h{n}/{base}';new=f'q217-a02-out-txt/hesper-h{n}-{base}.txt'
 oldb=r07.read(old);newb=r08.read(new);assert oldb==newb and sha(oldb)==h
 alias.append((p,old,new,h,sha(newb),'PASS'))
assert len(alias)==14;tab('q217_alias_recheck','manifest_path|prior_member|renamed_member|expected|actual|status',alias)
# Original archives, receipt and replay. No substitute for whole-chain dispatch.
S={};replays=[];all_stage=[]
with tempfile.TemporaryDirectory(prefix='pt019-r09-') as td:
 temp=Path(td)
 for s,expected in [('B','95c17aa53279bf10f20faf6093278b00ed7d61a2d7789e98b7a4409125d17c8d'),('C','baaf10e0a158c299b848b6d0d777858847e8511c3e55638777e9af97c5eae135'),('D','8b5b2497bbca6d9b12dbfbd95fd24fbc5a746181cbaf0d40e22c1f821da1d67c')]:
  name=f'PT019-Q199-GPT-C-S2{s}';base=f'q199/gptc-s2{s.lower()}/';b=r08.read(base+name+'.zip');assert sha(b)==expected;z=zopen(b);S[s]=z
  manifest(z,name+'/SHA256SUMS',name+'/',label=name+' original');z.extractall(temp);p=temp/name
  original={str(f.relative_to(p/'result')):f.read_bytes() for f in (p/'result').rglob('*') if f.is_file()}
  for run in (1,2):
   dst=temp/f'{s}-{run}';rc=subprocess.run([sys.executable,'-I','-S','-B',str(p/'recalc.py'),str(dst)],cwd=p,capture_output=True,timeout=90);assert rc.returncode==0,rc.stderr.decode()
   actual={str(f.relative_to(dst)):f.read_bytes() for f in dst.rglob('*') if f.is_file()};assert actual==original,(s,run,set(actual)^set(original))
   for member,data in sorted(actual.items()):replays.append((s,run,member,sha(original[member]),sha(data),'PASS'))
  file=f'audit_{dict(B=55,C=96,D=77)[s]}.tsv'; rr=rd(original[file]); assert len(rr)==dict(B=55,C=96,D=77)[s]
  all_stage.extend((s,int(r['ordinal']),r['site_id']) for r in rr)
  if s=='D':
   fp=rd(original['fp_order_local_counterexamples.tsv']);comp=rd(original['A268_completion.tsv']);event=rd(original['closure_event_ledger.tsv'])
  for member,data in original.items():
   if base+'result/'+member in r08.namelist():assert r08.read(base+'result/'+member)==data,(s,member)
# S2A original via supplied R07 archive, crosscheck exact 268 set.
b=r07.read('q199/gptc-s2a/PT019-Q199-GPT-C-S2A.zip');assert sha(b)=='a2bc39c1ea17d04122425224533cb85247f2bc90988f5d5169cbdfd552fb75a3';z=zopen(b);p='PT019-Q199-GPT-C-S2A/'
all_stage.extend(('A',int(r['ordinal']),r['site_id']) for r in rd(z.read(p+'result/audit_40.tsv')))
assert len(all_stage)==len(set(x[1] for x in all_stage))==len(set(x[2] for x in all_stage))==268
assert {(s,i,k) for s,i,k in all_stage}=={(r['stage'][-1],int(r['ordinal']),r['site_id']) for r in comp}
# Compare against Q194 original A class.
z=zopen(r07.read('q194/gptc-s2/PT019-Q194-GPT-C-S2.zip'));gn=next(n for n in z.namelist() if n.endswith('/gap_classification.tsv'));gap=rd(z.read(gn));assert {(i,k) for s,i,k in all_stage}=={(int(r['ordinal']),r['site_id']) for r in gap if r['category']=='a'}
tab('A268_recheck','stage|ordinal|site_id',sorted(all_stage,key=lambda x:x[1]));tab('S2_original_replay','stage|run|member|expected|actual|status',replays)
# Q208/209 original dispatch package: known empty-self-entry packaging error is not ignored.
z=zopen(r08.read('q209/PT019-Q208-Q209-PACK.zip'));p='PT019-Q208-Q209-PACK/';manifest(z,p+'SHA256SUMS',p,label='Q208-Q209 PACK',allow_self=True)
assert z.read(p+'q209/fp_order_local_counterexamples.tsv')==S['D'].read('PT019-Q199-GPT-C-S2D/result/fp_order_local_counterexamples.tsv')
# Frozen source via CP2; direct historical rank counterexample captured in the actual function.
c2=zopen(S['C'].read('PT019-Q199-GPT-C-S2C/inputs/PT019-Q190-A06-CP2.zip'));dom_b=c2.read('input/src/cl7chain_v4/dom7.py');assert sha(dom_b)=='b61348c49d1e221cbb6d320a4a94e8f0df30ee6ea150834a49941170492e1936'
ns={};exec(compile(dom_b,'dom7.py','exec'),ns);rank=ns['rank'];orig=r08.read('q200/a02/lem200.out').decode();mat=ast.literal_eval(re.search(r'CX r=5 a=8:.*?; A = (\[.*\])',orig).group(1));snaps={}
def trace(frame,evt,arg):
 if frame.f_code is rank.__code__ and evt in ('line','return') and 'M' in frame.f_locals and 'r' in frame.f_locals:
  j=frame.f_locals['r']
  if isinstance(j,int):snaps.setdefault(j,[row[:] for row in frame.f_locals['M']])
 return trace
sys.settrace(trace)
try: rr=rank(mat)
finally:sys.settrace(None)
assert rr==5 and max(abs(x).bit_length() for row in mat for x in row)==8
v=snaps[4][2][4];assert v==F(4823307872878392,73761638956445) and v.numerator.bit_length()==53 and v.denominator.bit_length()==47
assert max(abs(v.numerator).bit_length(),v.denominator.bit_length())>5*8+7
tab('q200_original_witness','a|rank|pivot|row|col|matrix|value|num_bits|den_bits|rejected_bound|status',[(8,rr,4,2,4,repr(mat),str(v),53,47,47,'COUNTEREXAMPLE replay')])
# Q207 E(n): read original function definitions; use exact integer ceiling equivalent, no float logs in independent loop.
src=r08.read('q207/a02/s407.py');t=ast.parse(src);nodes=[x for x in t.body if isinstance(x,ast.FunctionDef) and x.name in {'minrun','Pclosed','envelope'}];env={'math':math};exec(compile(ast.Module(body=nodes,type_ignores=[]),'s407.py','exec'),env)
def exactE(n):
 if n<2:return 0
 if n<64:return 1+sum(max(1,i.bit_length()) for i in range(1,n))
 m=n;q=0
 while m>=64:q|=m&1;m>>=1
 m+=q;R=(n-1)//m+1
 P=((2*n+m)//(m+1)-1).bit_length()
 return 6*n+8*P*n+12*(R-1)
N=5*(9**5-1);best=(-1,-1);cnt=0
for n in range(5,N+1):
 v=exactE(n);assert v==env['envelope'](n),(n,v,env['envelope'](n));best=max(best,(v,n));cnt+=1
assert best==(34934068,N);cost=66*N+84*best[0];assert cost==2953947552
phi=lambda h:32*h**3+116*h*h+148*h+64
assert 220*phi(50)+4==945442084
sums=[sum(int(row[k]) for row in event if row['route']=='ZR') for k in ('mul','mod','sub','compare')];assert sums==[67,48,24,52]
tab('q207_q208_q209_arithmetic','item|value|scope', [('E(n) exact original comparison count',cnt,'integer range 5..295240'),('Emax',best[0],'conditional model'),('argmax',best[1],'conditional model'),('407 conditional cost',cost,'actual listsort full binding OPEN'),('410 candidate beta50',220*phi(50)+4,'conditional'),('ZR mul',sums[0],'Q209 event'),('ZR mod',sums[1],'Q209 event'),('ZR sub',sums[2],'Q209 event'),('ZR compare',sums[3],'Q209 event'),('ZR M coefficient',sum(sums[:2]),'width conditional'),('ZR A coefficient',sum(sums[2:]),'width conditional')])
# S042: exact local failure evidence already re-executed twice by S2D, independently confirm three actual lift sets.
g7b=c2.read('input/frozen/g7.py');g7nodes=[x for x in ast.parse(g7b).body if isinstance(x,ast.FunctionDef) and x.name in {'in_V','lifts','rank'}];g7env={'F':F,'n':6,'H':4,'HN':19,'BOXNZ':[y for y in itertools.product(range(-4,5),repeat=5) if any(y)]};exec(compile(ast.Module(body=g7nodes,type_ignores=[]),'g7.py','exec'),g7env)
rows=[];basis=[(-1,0,-1,1,0,0),(-1,0,0,0,-1,1),(-1,1,0,0,1,-1),(-2,-2,0,2,-1,0)];v0=(0,0,1,1,2,2);v1=(1,2,2,3,0,1);assert rank(basis)==4
for row in fp:
 e=int(row['e']);Q=1<<e;u=ast.literal_eval(row['u']);A=ast.literal_eval(row['A']);x=ast.literal_eval(row['x']);assert u==[Q*p+q for p,q in zip(v0,v1)];ns['check_Ax'](u,A,x,3,'r09-local',True);assert math.atan2(1,Q)==math.atan2(1,Q+1) and F(1,Q+1)<F(1,Q)
 lv=g7env['lifts'](u);assert len(lv)==1772 and all(b in lv for b in basis);assert all(max(map(abs,h))<=23 and sum(i*j for i,j in zip(h,v0))==sum(i*j for i,j in zip(h,v1))==0 for h in lv);r=g7env['rank'](sorted(lv));assert r==4 and Q>23*sum(v1)==207
 rows.append((e,len(lv),r,row['frozen_outcome'],'PASS','specific u excluded from natural high-rank route; general reachability OPEN',sha(g7b)))
tab('s042_fp_and_lifts','e|lifts|rank|frozen_local_outcome|recheck|scope|g7_sha',rows)
# S040 check historical conditional coefficients (not S4 final).
q173=zopen(S['D'].read('PT019-Q199-GPT-C-S2D/inputs/PT019-Q173-GPT-C.zip'));p='PT019-Q173-GPT-C-CP04/';parse=lambda x:[F(k) for k in x.split(',')];tot=rd(q173.read(p+'total_candidates.tsv'));route=rd(q173.read(p+'route_components.tsv'));families=defaultdict(lambda:[F(0)]*5)
for r in route:
 key=(r['N'],r['dim_L']);families[key]=[x+y for x,y in zip(families[key],parse(r['exact_coeff_c0_to_c4']))]
for r in tot:
 key=(r['N'],r['dim_L']);expected=parse(r['exact_coeff_c0_to_c4']);actual=families[key] if key[1]!='max' else [max(v[i] for k,v in families.items() if k[0]==key[0]) for i in range(5)];assert actual==expected,(key,actual,expected)
base=[]
for r in tot:base.append(('Q173',r['N'],r['dim_L'],r['exact_coeff_c0_to_c4'],'historical accounted conditional, not S4'))
q194=zopen(r07.read('q194/gptc-s3/PT019-Q194-GPT-C-S3.zip'));p='PT019-Q194-GPT-C-S3/result/';rr=rd(q194.read(p+'p7_exclusive_candidates.tsv'));new=[]
for r in rr:
 if r['dim']=='max':continue
 old=parse(r['Q173_old_c0_c4']);lr=parse(r['LR2_c0_c4']);B=parse(r['B_c0_c4']);R=[F(r['full_R7_constant'])]+[F(0)]*4;assert old==families[('7',r['dim'])] and B==[x-y for x,y in zip(old,lr)];cand=[x+max(y,z) for x,y,z in zip(B,lr,R)];assert cand==parse(r['new_P7_acc_c0_c4']);new.append(cand);base.append(('Q194','7',r['dim'],','.join(map(str,cand)),'historical conditional envelope, not S4'))
mx=[max(v[i] for v in new) for i in range(5)];assert mx==parse(next(r['new_P7_acc_c0_c4'] for r in rr if r['dim']=='max'));ee=rd(q194.read(p+'envelopes.tsv'));match=[r for r in ee if parse(r['exact_coeff_c0_c4'])==mx];assert match
base.append(('Q194','7','max',','.join(map(str,mx)),'historical conditional envelope, not S4'))
tab('s040_prior_coefficients','archive|N|dim|exact_coeff_c0_c4|scope',base)
# S041 prior archived R01 receipt only; do not claim full T6 original newly loaded.
R1=zopen(res.read('PT019-M2-SWEEP-R01.zip'));manifest(R1,'SHA256SUMS',label='R01 archived report')
t6=rd(R1.read('result/v10_receipt_comparison.tsv'));assert len(t6)==60 and all(x['Q178_expected_sha']==x['actual_T6_v10_U2_sha'] and x['status']=='MATCH' for x in t6)
assert Counter(x['archived_round'] for x in t6)=={'1':30,'2':30};assert len({x['file'] for x in t6})==30
for n in (1,2):assert len({x['file'] for x in t6 if int(x['archived_round'])==n})==30
(out/'s041_archived_receipt.tsv').write_bytes(R1.read('result/v10_receipt_comparison.tsv'))
# original list pinned from resume, exact three rows only
li=res.read('PT019-M2-SWEEP-LIST.zip');assert sha(li)=='99844875a0b46c231b28a26701472028070ad560f41d3ffc58b6c9ac033e4ba9';z=zopen(li);p='PT019-M2-SWEEP-LIST/';manifest(z,p+'SHA256SUMS',p,label='frozen v2 list');frozen=[]
for line in z.read(p+'PT019-M2-SWEEP-LIST.md').decode().splitlines():
 if re.match(r'^\| S04[012] \|',line):frozen.append([x.strip() for x in line.strip('|').split('|')][:4])
assert len(frozen)==3;tab('frozen_rows','id|row|cell|original_color',frozen)
tab('input_pins','archive|sha256|bytes',pins);tab('manifest_verification','scope|member|expected|actual|status',checks)
print('manifest records',len(checks),Counter(x[-1] for x in checks));print('original S2 result files per run',Counter(x[0] for x in replays if x[1]==1));print('Q217 aliases',len(alias),'A268',len(all_stage),'E(n)',cnt,'FP local',len(rows),'T6 archived rows',len(t6),'prior coefficients',len(base))
