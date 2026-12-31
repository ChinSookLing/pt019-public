#!/usr/bin/env python3
"""R04 offline verifier. Inputs are unchanged external historical ZIPs.
Usage: python3 -I -S -B verify.py --resume /path/RESUME.zip --sources /path/archives --out /path/new-result
No network; CP06 is re-executed only in temporary scratch.
"""
import argparse, ast, collections, csv, hashlib, io, itertools, json, math, pathlib, re, subprocess, sys, tempfile, zipfile
from fractions import Fraction as F
P=pathlib.Path
if hasattr(sys,'set_int_max_str_digits'): sys.set_int_max_str_digits(0)
H=lambda b:hashlib.sha256(b).hexdigest()
EXPECTED={
 'PT019-M2-SWEEP-RESUME.zip':'7b5fbd9d68422d8771b3dc31b5d0828d13e7e280c5e2e840633d211053b111c8',
 'PT019-Q166-GPTC-PACK.zip':'df5f4b969508d2de4e8cedb98cce0534ff2c279058be8be90e57386e94c0857a',
 'PT019-Q166-GPT-C-CP06.zip':'d328a31e69620892a96dec560e6b925198875d17cbd751efe3524d25b61afa1c',
 'PT019-Q173-PACK.zip':'d5f67cd62dfd665db0d8488f3092d515364e984c761bee3c615b04f6dce624aa',
 'PT019-Q173-GPT-C-T3-FINAL.zip':'9e716147c23ff6600aa1ebff55fc7916d4d12cbec3d343f44b84354e2b2ebb29'}

def main():
 a=argparse.ArgumentParser();a.add_argument('--resume',required=True,type=P);a.add_argument('--sources',required=True,type=P);a.add_argument('--out',required=True,type=P);args=a.parse_args();O=args.out;O.mkdir(parents=True,exist_ok=True)
 def w(name,head,rows):
  with (O/name).open('w',encoding='utf-8',newline='') as f:
   z=csv.writer(f,delimiter='\t',lineterminator='\n');z.writerow(head);z.writerows(rows)
 receipts=[];pins=[]
 class Archive:
  def __init__(self,label,data,manifest='SHA256SUMS'):
   self.label=label;self.data=data;self.z=zipfile.ZipFile(io.BytesIO(data));assert self.z.testzip() is None,label
   fs=[n for n in self.z.namelist() if not n.endswith('/')];assert len(fs)==len(set(fs));assert all(not n.startswith('/') and '..' not in P(n).parts for n in fs)
   names=[n for n in fs if n==manifest or (n.count('/')==1 and n.endswith('/'+manifest))];assert len(names)==1,(label,names)
   self.prefix=names[0].removesuffix(manifest);self.fs=fs;ls=[]
   for line in self.z.read(names[0]).decode().splitlines():
    if not line.strip():continue
    h,n=line.split(maxsplit=1);n=n.lstrip('*').removeprefix('./');assert re.fullmatch('[0-9a-f]{64}',h);assert H(self.get(n))==h,(label,n);ls.append(n)
   assert len(ls)==len(set(ls));assert {self.prefix+n for n in ls}==set(fs)-{names[0]},(label,'manifest coverage')
   receipts.append((label,H(data),len(ls),'PASS'))
  def get(self,n):return self.z.read(self.prefix+n)
  def pin(self,n):
   b=self.get(n);pins.append((self.label,n,H(b),len(b)));return b
  def rows(self,n):return list(csv.DictReader(io.StringIO(self.get(n).decode()),delimiter='\t'))
 def ext(name,manifest='SHA256SUMS'):
  p=args.resume if name.endswith('RESUME.zip') else args.sources/name;b=p.read_bytes();assert H(b)==EXPECTED[name],name;return Archive(name,b,manifest)
 resume=ext('PT019-M2-SWEEP-RESUME.zip','SHA256SUMS.txt');ls=Archive('v2 list',resume.get('PT019-M2-SWEEP-LIST.zip'));assert H(ls.data).startswith('99844875');
 for k in (1,2,3):Archive('R0'+str(k),resume.get('PT019-M2-SWEEP-R0'+str(k)+'.zip'))
 frozen=ls.pin('PT019-M2-SWEEP-LIST.md').decode();rows=[]
 for line in frozen.splitlines():
  if re.match(r'^\| S\d{3} \|',line):
   q=[v.strip() for v in line.split('|')[1:-1]];rows.append(q[:4])
 assert len(rows)==88 and [r[0] for r in rows]==[f'S{i:03d}' for i in range(1,89)]
 w('frozen_rows.tsv',['id','row','cell','color'],rows[6:13]);assert all(r[1]=='M2 G3 工程・總量' for r in rows[6:13])
 src=ext('PT019-Q166-GPTC-PACK.zip');cp=ext('PT019-Q166-GPT-C-CP06.zip');q173=ext('PT019-Q173-PACK.zip');t3=ext('PT019-Q173-GPT-C-T3-FINAL.zip');assert q173.get('docs/PT019-Q166-GPT-C-CP06.zip')==cp.data
 old=Archive('Q173 CP04 nested',t3.get('inputs/PT019-Q173-GPT-C.zip'))
 for n in ['docs/PT019-M2-PATHTABLE-v1.3.md','docs/PT019-Q122-A03.md','docs/PT019-Q160-A02.md','docs/PT019-Q161-A03.md','a49/poly45.py','a49/selector.py','a49/Q109-NOTE.txt','a49/zip/PT019-Q109-A49-T01-selector-v0.1-poly45v2.zip','logs/q161/l146/witreplay161.out','logs/q109/run/out/rc.txt','logs/q109/logs/rc_cl7.txt']:
  b=src.pin('inputs/'+n);assert b==cp.get('inputs/'+n),n
 q173.pin('docs/PT019-Q171-A00.md');cp.pin('scope_ledger_cp06.tsv');cp.pin('CHECKPOINT.md');t3.pin('PT019-Q173-GPT-C.md');old.pin('residuals.tsv')
 # S009: reconstruct historical path partition from individual row status, not totals row.
 pt=src.get('inputs/docs/PT019-M2-PATHTABLE-v1.3.md').decode();sec=pt.split('## 7 ·',1)[1];parts=[]
 for line in sec.splitlines():
  cells=[v.strip().replace('**','') for v in line.split('|')[1:-1]]
  if len(cells)==6 and re.fullmatch(r'(?:[67]\.\d+[a-z]?|A[1-5]|L)',cells[0]):parts.append(cells)
 assert len(parts)==41 and len({r[0] for r in parts})==41
 count=collections.Counter((r[3],r[2]) for r in parts);assert [count['阻塞',i] for i in ('PROOF','TEST','OPEN','GAP')]==[0,21,2,3];assert [count['非阻塞',i] for i in ('PROOF','TEST','OPEN','GAP')]==[9,3,3,0]
 w('path_partition.tsv',['id','scope','status','blocking','type','obligation'],parts)
 w('path_counts.tsv',['partition','PROOF','TEST','OPEN','GAP','total'],[(g,*[count[g,i] for i in ('PROOF','TEST','OPEN','GAP')],sum(count[g,i] for i in ('PROOF','TEST','OPEN','GAP'))) for g in ('阻塞','非阻塞')])
 # S007-008: Q109 ZIP is not supplied with a separate internal SHA manifest; compare its frozen members bytewise to the pinned original copies.
 b=src.get('inputs/a49/zip/PT019-Q109-A49-T01-selector-v0.1-poly45v2.zip');assert H(b)=='a67b381d087f3cf3ea6fbede520390f6fdd0c45fff6e956de06cd4507ab7bff6';z=zipfile.ZipFile(io.BytesIO(b));assert z.testzip() is None
 qrows=[]
 for n in sorted(x for x in z.namelist() if not x.endswith('/')):
  key=P(n).name;raw=z.read(n);assert raw==src.get('inputs/a49/'+key);qrows.append((key,H(raw),'PASS'))
 assert len(qrows)==5;w('q109_member_verification.tsv',['member','sha256','byte_equal'],qrows)
 pcode=src.get('inputs/a49/poly45.py');assert H(pcode)=='a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e'
 tree=ast.parse(pcode);egcd=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='egcd');assert any(isinstance(x,ast.While) for x in ast.walk(egcd)) and not any(isinstance(x,ast.Call) and isinstance(x.func,ast.Name) and x.func.id=='egcd' for x in ast.walk(egcd));env={};exec(compile(tree,'pinned poly45.py','exec'),env)
 p=(1,0,1,1,2);q=(0,1,1,2,1);polys=env['polygons'](p,q);assert len(polys)==8
 ns=(10,50,100,200,500,900,990,1000,1100,1500,2000,3000,5000,10000);a,b=0,1;fibs={}
 for n in range(1,max(ns)+1):
  a,b=b,a+b
  if n in ns:fibs[n]=(b,a)
 tests=[]
 for n,(a,b) in fibs.items():
  for s,r in itertools.product((1,-1),repeat=2):
   x,y=s*a,r*b;g,c,d=env['egcd'](x,y);assert g==math.gcd(x,y)==1 and c*x+d*y==g
   xx,yy=x,y;steps=0
   while yy:xx,yy=yy,xx%yy;steps+=1
   width=max(abs(x).bit_length(),abs(y).bit_length());assert steps<=2*width+3
   u=tuple(x*pp+y*qq for pp,qq in zip(p,q));assert all(u);wit=env['rule'](p,q,x,y,polys);assert wit is not None;t=wit[0];D=t.denominator;A=t.numerator;res=min(6*min((A*v)%D,D-(A*v)%D)-D for v in u);assert 0<A<D and res>=0
   tests.append((n,s,r,width,steps,2*width+3,H(str(x).encode()),H(str(y).encode()),A,D,res,wit[3],wit[4],'PASS'))
 assert len(tests)==56;w('poly45_v2_new_stress.tsv',['fib_n','sign_a','sign_b','max_bits','euclid_steps','step_bound','a_sha','b_sha','time_num','time_den','min_closed_residual','interpolation','degeneracy','result'],tests)
 # Illustrative recursion reproduction; NOT the historical Q090 source or witness.
 sys.setrecursionlimit(1000)
 def recursive_gcd(a,b):return recursive_gcd(b,a%b) if b else abs(a)
 rr=[]
 for n in (900,1100,2000):
  a,b=fibs[n];status='PASS'
  try:assert recursive_gcd(a,b)==1
  except RecursionError:status='RecursionError'
  rr.append((n,1000,status,env['egcd'](a,b)[0],'illustrative only; original Q090 source absent'))
 assert rr[0][2]=='PASS' and all(r[2]=='RecursionError' for r in rr[1:]);w('recursive_model.tsv',['fib_n','recursion_limit','generic_recursive_gcd','pinned_v2_gcd','scope'],rr)
 # S012: archived Q161 exact integer certificates checked; not a plane-low hit.
 ws=[]
 for line in src.get('inputs/logs/q161/l146/witreplay161.out').decode().splitlines():
  if not line.startswith('{'):continue
  j=json.loads(line);u=j['u'];_,a,d,br=j['a49'][0];A,D=int(a),int(d);res=min(6*min((A*v)%D,D-(A*v)%D)-D for v in u);assert j['L146']==1 and j['route']=='table' and br=='rank1' and 0<A<D and res>=0;ws.append((','.join(map(str,u)),A,D,j['L146'],br,res,'PASS'))
 assert len(ws)==6;w('q161_archived_closed.tsv',['u','A','D','L146','branch','min_residual','result'],ws)
 # S010: rerun the archived CP06 and CP05, verify every root TSV bytewise.
 with tempfile.TemporaryDirectory(prefix='r04-cp06-') as tmp:
  cp.z.extractall(tmp);d=P(tmp)/cp.prefix;proc=subprocess.run([sys.executable,'-I','-S','-B','recalc.py','--rebuild-cp05'],cwd=d,capture_output=True,text=True,timeout=180);assert proc.returncode==0,proc.stderr;assert 'CP05 rerun TSV byte equality: 13' in proc.stdout;assert 'integrated cost rows=2289' in proc.stdout
  (O/'cp06_replay.stdout').write_text(proc.stdout,encoding='utf-8');(O/'cp06_replay.stderr').write_text(proc.stderr,encoding='utf-8');r=[]
  for n in sorted(x.removeprefix(cp.prefix) for x in cp.fs if x.startswith(cp.prefix) and x.removeprefix(cp.prefix).count('/')==0 and x.endswith('.tsv')):
   b0=cp.get(n);b1=(d/n).read_bytes();assert b0==b1,n;r.append((n,H(b0),H(b1),'PASS'))
  assert len(r)==29;w('cp06_replay.tsv',['file','archived_sha','rerun_sha','comparison'],r)
 # S011: Q173 exact family decomposition. Q194 published equations, not Q183 original numerical archive.
 old.pin('route_components.tsv');old.pin('total_candidates.tsv');routes=old.rows('route_components.tsv');totals=old.rows('total_candidates.tsv')
 coeff=lambda row:tuple(map(F,row['exact_coeff_c0_to_c4'].split(',')))
 psum=lambda xs:tuple(map(sum,zip(*xs)))
 cm=lambda xs:tuple(map(max,zip(*xs)))
 fmt=lambda xs:','.join(map(str,xs))
 A=lambda s:s+1;M=lambda s,t:(s+1)*(t+1);G=lambda k:(2*k+1)*(k+1)**2;phi=lambda b:32*b**3+116*b*b+148*b+64
 allnew=[];oldrows=[];pr=[]
 for dim in range(1,6):
  rs=[r for r in routes if r['N']=='7' and r['dim_L']==str(dim)];Q=psum(map(coeff,rs));ls=[r for r in rs if r['component']=='LR2-SQ formula and integer closure'];assert len(ls)==1;L=coeff(ls[0]);B=tuple(x-y for x,y in zip(Q,L));assert all(x>=0 for x in B) and Q==coeff(next(r for r in totals if r['N']=='7' and r['dim_L']==str(dim)))
  e={1:1342,2:1112,3:1059}.get(dim);H0=2**e if e is not None else 954**2;h=H0.bit_length();k=e+6 if e is not None else 26;S=12*H0;T=12*S*S+24*S+24;N6=min(T,2**(2*e+9)-1) if e is not None else T;qg=4*h+k+10;qa=qg if e is not None else 161;U=h+k+1
  p0=10129792*h**3+68610158*h*h+156550939*h+120240924;p1=10084608*h**3+68328480*h*h+155953320*h+119806920;p2=5042304*h**3+34164240*h*h+77976660*h+59903460;P0=p0+S*p1+S*S*p2
  d=2*h+4;p=d+k;z=p+1;w0=qg+2*d;ep=3*k+4;tp=qg+ep;ts=tp+1
  E=16*k**3+86*k*k+151*k+87;V=48*phi(p)+32*phi(z);J=35*phi(z)+phi(qg)+2*phi(d)+4*phi(w0)+3*phi(tp)+phi(ts);R=E+N6*V+J;Dom=G(k)+A(k)+12*M(h,k)+6*A(h+k)+12*A(U);Pad=2*M(k,k)
  Ok=2*A(qa)+12*M(qa,U)+12*M(qa+U,qa)+12*A(qa)+6*M(3,qa)+6*A(qa+3);Min=12*M(qa,U)+12*M(qa+U,qa)+17*A(qa)+M(3,qa)+A(qa+3)
  nd=5 if e is not None else 4;only=P0+R+Dom+Pad+Ok;shared=(nd-1)*Ok+Min;full=only+shared;C=(F(full),0,0,0,0);new=tuple(x+y for x,y in zip(B,cm([L,C])));allnew.append(new);oldrows.append(Q);s=str(full)
  assert (len(s),s[:7])==[(827,'1708607'),(688,'3270134'),(656,'3483001'),(25,'7980306'),(25,'7980306')][dim-1]
  pr.append((dim,len(rs),fmt(Q),fmt(B),fmt(L),h,k,qg,qa,nd,only,shared,full,fmt(new),fmt(map(math.ceil,new)),len(s),s[:7],'PASS'))
 assert cm(oldrows)==coeff(next(r for r in totals if r['N']=='7' and r['dim_L']=='max'));new=cm(allnew);c=[math.ceil(v) for v in new];assert c[1:]==[7966733117423468940,71635255342635235,491894525747762,1048281902100];assert len(str(c[0]))==827 and str(c[0])[:7]=='1708607'
 w('p7_q194_recalc.tsv',['dim','route_rows','Qd_exact','Bd_exact','Ld_exact','h','k','qgeom','qaccept','nd','R7_only','shared','R7_full','new_exact','new_ceil','full_digits','full_leading7','comparison_reported'],pr)
 w('p7_q194_global.tsv',['scope','exact_c0_to_c4','ceil_c0_to_c4','comparison'],[('Q173 old global',fmt(cm(oldrows)),fmt(map(math.ceil,cm(oldrows))),'exact original match'),('Q194 conditional new global',fmt(new),fmt(c),'c0 leading7/digits, c1-c4 ceiling exact match to Q194 report; not original Q183')])
 w('manifest_verification.tsv',['archive','sha256','manifest_members','result'],receipts);w('source_pins.tsv',['archive','member','sha256','bytes'],pins)
 print('PASS: frozen R04 7 cells; path 41=26+15; v2 stress 56/56; CP06 29/29 and CP05 13/13; Q161 6/6 archived closed; P7 Q173 5/5 plus max and Q194 5/5 reported leading digits, four ceiling coefficients exact.')
if __name__=='__main__':main()
