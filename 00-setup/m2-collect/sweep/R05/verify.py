#!/usr/bin/env python3
"""Offline R05 receipt verification. All historical archives remain read-only.
python3 -I -S -B verify.py --resume RESUME.zip --r04 R04.zip --supply SUPPLY.zip --t3 T3.zip --out result-new [--replay-t3]
"""
import argparse, collections, csv, hashlib, io, json, math, pathlib, re, subprocess, sys, tempfile, zipfile
from fractions import Fraction as F
P=pathlib.Path
if hasattr(sys,'set_int_max_str_digits'): sys.set_int_max_str_digits(0)
H=lambda b:hashlib.sha256(b).hexdigest()
EXPECTED={'resume':'7b5fbd9d68422d8771b3dc31b5d0828d13e7e280c5e2e840633d211053b111c8','r04':'3345a750809b264e852aeb133b010787451995e6faf7862c2056397cd10405e4','supply':'a0000e753f2b33313d03210238c70e36c42df63c97cdbb9824d135b489d5c576','t3':'9e716147c23ff6600aa1ebff55fc7916d4d12cbec3d343f44b84354e2b2ebb29','list':'99844875a0b46c231b28a26701472028070ad560f41d3ffc58b6c9ac033e4ba9'}

def main():
 a=argparse.ArgumentParser()
 for key in ('resume','r04','supply','t3','out'):a.add_argument('--'+key,required=True,type=P)
 a.add_argument('--replay-t3',action='store_true');args=a.parse_args();out=args.out;out.mkdir(parents=True,exist_ok=True)
 def w(name,head,rows):
  with (out/name).open('w',encoding='utf-8',newline='') as f:
   z=csv.writer(f,delimiter='\t',lineterminator='\n');z.writerow(head);z.writerows(rows)
 manifest=[];pins=[]
 class A:
  def __init__(self,label,data,man='SHA256SUMS'):
   self.label=label;self.data=data;self.z=zipfile.ZipFile(io.BytesIO(data));assert self.z.testzip() is None
   fs=[n for n in self.z.namelist() if not n.endswith('/')];assert len(fs)==len(set(fs));assert all(not n.startswith('/') and '..' not in P(n).parts for n in fs)
   names=[n for n in fs if n==man or (n.count('/')==1 and n.endswith('/'+man))];assert len(names)==1,(label,names)
   self.prefix=names[0].removesuffix(man);ls=[]
   for line in self.z.read(names[0]).decode().splitlines():
    if not line.strip():continue
    h,n=line.split(maxsplit=1);n=n.lstrip('*').removeprefix('./');assert H(self.get(n))==h,(label,n);ls.append(n)
   assert len(ls)==len(set(ls));assert {self.prefix+n for n in ls}==set(fs)-{names[0]}
   manifest.append((label,H(data),len(ls),'PASS'))
  def get(self,n):return self.z.read(self.prefix+n)
  def pin(self,n):
   b=self.get(n);pins.append((self.label,n,H(b),len(b)));return b
  def rows(self,n):return list(csv.DictReader(io.StringIO(self.get(n).decode()),delimiter='\t'))
 def ext(key,man='SHA256SUMS'):
  b=getattr(args,key).read_bytes();assert H(b)==EXPECTED[key],key;return A(key,b,man)
 resume=ext('resume','SHA256SUMS.txt');r04=ext('r04');supply=ext('supply','SHA256SUMS.txt');t3=ext('t3')
 ls=A('list',resume.get('PT019-M2-SWEEP-LIST.zip'));assert H(ls.data)==EXPECTED['list'];r01=A('R01',resume.get('PT019-M2-SWEEP-R01.zip'));A('R02',resume.get('PT019-M2-SWEEP-R02.zip'));A('R03',resume.get('PT019-M2-SWEEP-R03.zip'))
 frozen=[]
 for l in ls.pin('PT019-M2-SWEEP-LIST.md').decode().splitlines():
  if re.match(r'^\| S\d{3} \|',l):frozen.append([v.strip() for v in l.split('|')[1:-1]][:4])
 assert [r[0] for r in frozen]==[f'S{i:03d}' for i in range(1,89)];w('frozen_rows.tsv',['id','row','cell','color'],frozen[13:22])
 # Supplement sub-manifests: distinguish absent bytes from a hash mismatch.
 checks=[]
 def sub(man,base,archive=supply,alias=None):
  for line in archive.get(man).decode().splitlines():
   if not line.strip():continue
   h,n=line.split(maxsplit=1);n=n.lstrip('*').removeprefix('./');path=base+n
   if alias and n in alias:path=alias[n]
   try:b=archive.get(path)
   except KeyError:checks.append((man,n,h,'','ABSENT'));continue
   got=H(b);assert got==h,(man,n,h,got);checks.append((man,n,h,got,'MATCH'))
 sub('q100/SHA256SUMS','q100/');sub('q183/SHA256SUMS','q183/');sub('q100/result/outputs.sha256','q100/result/');sub('q100/k11/KIT.SHA256SUMS','q100/k11/')
 w('supplement_inner_checks.tsv',['manifest','member','expected','actual','status'],checks)
 for n in ('q090/PT019-Q090.md','q090/PT019-Q090-A00.md','q100/PT019-Q100-A03.md','q100/result/latest.json','q100/result/summary.txt','q100/result/hashes.txt','q100/result/plan.txt','q100/result/run.log.tail','q100/result/k11-pt019-q100-stress.done','q100/k11/q100_stress.py','q183/PT019-Q183.md','q183/PT019-Q183-A00.md'):supply.pin(n)
 raw=supply.get('q100/result/summary.txt').decode();latest=json.loads(supply.get('q100/result/latest.json'));plan=supply.get('q100/result/plan.txt').decode().splitlines();assert len(plan)==len(set(plan))==136
 g=[]
 for m in re.finditer(r'^(\w+) rows=(\d+) noexc=(\d+) ref_ok=(\d+) iter<=bound=(\d+)/(\d+) max_bits=(\d+)',raw,re.M):
  group=m[1];r,no,ref,it,den,bits=map(int,m.groups()[1:]);assert r==no==ref and it==den;g.append((group,sum(p.startswith(group+':') for p in plan),r,no,ref,it,den,bits))
 assert len(g)==8 and sum(x[1] for x in g)==136 and sum(x[2] for x in g)==56526 and latest['tasks_done']==latest['of']==136 and latest['fail_rows']==0 and latest['done'] and not latest['incident'] and not latest['stopped']
 assert 'VERDICT ALL-PASS (TEST)' in raw and len(re.findall(r'^  CR:',raw,re.M))==60 and 'frozen raises at 42 of 81 n values; first n=999; v2 returned on all, ref_ok 81/81' in raw
 w('q100_receipt_recount.tsv',['group','planned_tasks','rows','noexc','ref_ok','step_pass','step_applicable','max_bits'],g+ [('TOTAL',sum(x[1] for x in g),sum(x[2] for x in g),sum(x[3] for x in g),sum(x[4] for x in g),sum(x[5] for x in g),sum(x[6] for x in g),max(x[7] for x in g))])
 # Exact v2 and related source hashes pinned in R04, not present in Q100 kit.
 qr=r04.rows('result/q109_member_verification.tsv');r4pins={x['member']:x['sha256'] for x in qr};cross=[]
 for name in ('lattice.py','selector.py','poly45.py'):
  h=r4pins[name];assert h in supply.get('q100/k11/KIT.SHA256SUMS').decode();cross.append((name,h,'R04 previously verified Q109 member vs Q100 v2 kit pin','MATCH (receipt cross-pin; not current kit source bytes)'))
 # R01 prior verified receipt, not a new CL6 execution.
 q178=r01.rows('result/q178_input_verification.tsv');assert len(q178)==11 and all(r['expected']==r['actual'] and r['status']=='MATCH' for r in q178)
 q183=next(r for r in q178 if r['member']=='PT019-Q183-A00.md');assert q183['actual']==H(supply.get('q183/PT019-Q183-A00.md'));cross.append(('Q183-A00',q183['actual'],'R01 original Q178 input pin vs current supplement bytes','MATCH'))
 rebuild=r01.rows('result/v10_rebuild.tsv');assert len(rebuild)==2 and len({r['sha256'] for r in rebuild})==1 and all(r['status']=='MATCH' for r in rebuild)
 rc=r01.rows('result/v10_receipt_comparison.tsv');assert len(rc)==60 and all(r['Q178_expected_sha']==r['actual_T6_v10_U2_sha'] and r['status']=='MATCH' for r in rc)
 by=collections.defaultdict(dict)
 for r in rc:by[r['archived_round']][(r['case'],r['file'])]=r['actual_T6_v10_U2_sha']
 assert set(by)=={'1','2'} and len(by['1'])==len(by['2'])==30 and by['1']==by['2']
 s=r01.rows('result/summary.tsv');c=r01.rows('result/certificate_recheck.tsv');assert sum(int(r['records']) for r in c if r['N']=='5')==14228 and sum(int(r['records']) for r in c if r['N']=='6')==485
 w('r01_receipt_recheck.tsv',['check','count','status'],[(r['check'],r['count'],'R01 archived verified receipt; '+r['status']) for r in s]+[('round_1_vs_2_same_filename_hash',len(by['1']),'MATCH on archived R01 TSV; not fresh raw run')])
 # The v9 comparison itself was archived by T6; R01 only carries its hash, not its rows.
 prior=r01.rows('result/manifest_verification.tsv');v9=[r for r in prior if r['member'].endswith('result/v9_receipt_compare.tsv')];assert len(v9)==1 and v9[0]['expected']==v9[0]['actual'];cross.append(('T6 v9_receipt_compare.tsv',v9[0]['actual'],'R01 archival hash of table only','PENDING actual rows and Q182 adoption/replay originals'))
 # T3 original exact byte pin (Q183-A00) and nested CP04 receipts.
 assert H(t3.data) in supply.get('q183/PT019-Q183-A00.md').decode();old=A('Q173 CP04 nested',t3.get('inputs/PT019-Q173-GPT-C.zip'))
 cross.append(('Q173 T3 FINAL',H(t3.data),'Q183-A00 exact stated SHA','MATCH'))
 t3.pin('PT019-Q173-GPT-C.md');t3.pin('replay.log');old.pin('route_components.tsv');old.pin('total_candidates.tsv')
 w('cross_pins.tsv',['source','sha256','comparison','status'],cross)
 if args.replay_t3:
  with tempfile.TemporaryDirectory() as tmp:
   t3.z.extractall(tmp);root=P(tmp)/t3.prefix
   proc=subprocess.run([sys.executable,'-I','-S','-B','recalc.py'],cwd=root,capture_output=True,check=True,timeout=120)
   rr=[]
   for line in t3.get('SHA256SUMS').decode().splitlines():
    h,n=line.split(maxsplit=1);n=n.lstrip('*').removeprefix('./');got=H((root/n).read_bytes());assert got==h,n;rr.append((n,h,got,'MATCH'))
   assert len(rr)==26;w('t3_replay.tsv',['member','expected','replayed','status'],rr);(out/'t3_replay.stdout').write_bytes(proc.stdout)
 # Q177 report section 1-4 exact independent reconstruction, only V2/coarse/cold or hot.
 # Reported leading digits are truncated display, not full coefficient receipt.
 params=[(1,1391,2**1391-1,1397),(2,1123,2**1123-1,1129),(3,1062,2**1062-1,1068),(4,20,954**2,26),(5,20,954**2,26)]
 reported=[('66816',856,'94666',855),('15650',695,'22189',694),('24903',658,'35315',657),('79803',25,'13457',25),('79803',25,'13457',25)]
 def phi(b):return 32*b**3+116*b*b+148*b+64
 def Aop(s):return s+1
 def M(s,t):return (s+1)*(t+1)
 def p0(h):return 10129792*h**3+68610158*h*h+156550939*h+120240924
 def p1(h):return 10084608*h**3+68328480*h*h+155953320*h+119806920
 def p2(h):return 5042304*h**3+34164240*h*h+77976660*h+59903460
 rows=[];cc={}
 for (dim,h,H0,k),(lc,dc,lh,dh) in zip(params,reported):
  S=12*H0;N=12*S*S+24*S+24;U=h+k+1;q=4*h+k+10;d=2*h+4;p=d+k;z=p+1;ww=q+2*d;ep=3*k+4;tp=q+ep;ts=tp+1
  prep=p0(h)+S*p1(h)+S*S*p2(h);E=16*k**3+86*k*k+151*k+87;V=48*phi(p)+32*phi(z);J=35*phi(z)+phi(q)+2*phi(d)+4*phi(ww)+3*phi(tp)+phi(ts);read=E+N*V+J
  dom=2*k**3+12*h*k+5*k*k+30*h+35*k+44;ok=288*h*h+216*h*k+36*k*k+1640*h+608*k+2350;pad=2*M(k,k);n=5 if dim<=3 else 4
  mn=12*M(q,U)+12*M(q+U,q)+17*Aop(q)+M(3,q)+Aop(q+3)
  hot=read+dom+pad+n*ok+mn;cold=prep+hot;cc[dim]=cold
  assert (str(cold)[:5],len(str(cold)),str(hot)[:5],len(str(hot)))==(lc,dc,lh,dh),(dim,str(cold)[:5],len(str(cold)),str(hot)[:5],len(str(hot)))
  rows.append((dim,h,H0,k,S,N,U,q,prep,read,dom,pad,n,ok,mn,cold,hot,len(str(cold)),str(cold)[:5],len(str(hot)),str(hot)[:5],'MATCH report displayed 5 digits; not original Q177 TSV equality'))
 w('q177_coarse_v2_recalc.tsv',['dim','h','H','k','S','N6','U','q','prep','read','dom','signed_pad','ok_count','ok_once','min_eq','cold','hot','cold_digits','cold_leading5','hot_digits','hot_leading5','status'],rows)
 # Original Q173 189 route rows: verify each family sum vs archived totals, then original Q177 cold composition.
 parse=lambda s:tuple(F(v) for v in s.split(','));fmt=lambda v:','.join(str(x) for x in v)
 plus=lambda x,y:tuple(a+b for a,b in zip(x,y));minus=lambda x,y:tuple(a-b for a,b in zip(x,y));cm=lambda vs:tuple(max(v[i] for v in vs) for i in range(5));zero=(F(0),)*5
 routes=old.rows('route_components.tsv');totals=old.rows('total_candidates.tsv');assert len(routes)==189
 grouped=collections.defaultdict(list)
 for r in routes:grouped[(int(r['N']),int(r['dim_L']))].append(r)
 oldtot={ (int(r['N']),r['dim_L']):parse(r['exact_coeff_c0_to_c4']) for r in totals};assert len(grouped)==9
 fam=[];orig=[];exclusive=[];add=[]
 for (N,dim),rr in sorted(grouped.items()):
  qd=zero
  for r in rr:qd=plus(qd,parse(r['exact_coeff_c0_to_c4']))
  assert qd==oldtot[N,str(dim)]
  if N!=7:continue
  orig.append(qd);ldrows=[r for r in rr if r['component']=='LR2-SQ formula and integer closure'];assert len(ldrows)==1;ld=parse(ldrows[0]['exact_coeff_c0_to_c4']);bd=minus(qd,ld);cd=(F(cc[dim]),*zero[1:]);ex=plus(bd,cm([ld,cd]));ad=plus(qd,cd);assert all(x<=y for x,y in zip(ex,ad));exclusive.append(ex);add.append(ad);fam.append((dim,len(rr),fmt(qd),fmt(bd),fmt(ld),fmt(cd),fmt(ex),fmt(ad),'conditional original Q177 parameter reconstruction'))
 assert len(fam)==5;og=cm(orig);assert og in [v for (N,k),v in oldtot.items() if N==7 and not k.isdigit()]
 exg=cm(exclusive);adg=cm(add);globaladd=plus(og,(F(max(cc.values())),*zero[1:]));assert all(x<=y<=z for x,y,z in zip(exg,adg,globaladd))
 w('q177_exclusive_recalc.tsv',['dim','old_rows','Qd','Bd','Ld','Cd','exclusive','additive_per_dim','status'],fam)
 w('q177_global_recalc.tsv',['model','coefficients','ceil_coefficients'],[(name,fmt(v),fmt(math.ceil(x) for x in v)) for name,v in [('old_Q173',og),('exclusive_coeffmax',exg),('additive_per_dim',adg),('additive_global',globaladd)]])
 w('manifest_verification.tsv',['archive','sha256','entries','status'],manifest);w('source_pins.tsv',['archive','member','sha256','bytes'],pins)
 print('R05: receipt verification and conditional arithmetic completed; no historical Q100/Q179/Q180 or full CL6/CL7 rerun.')
if __name__=='__main__':main()
