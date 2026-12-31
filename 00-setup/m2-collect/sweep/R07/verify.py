#!/usr/bin/env python3
"""R07 offline audit. Read-only historical zips; no full chain replay. External
text receipts quoted in report are read via Library and are NOT raw-byte pins.
python3 -I -S -B verify.py --root /mnt/data --out /tmp/r07-a
"""
import argparse,csv,hashlib,io,math,pathlib,re,sys,zipfile
from fractions import Fraction as F
P=pathlib.Path
H=lambda b:hashlib.sha256(b).hexdigest()
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
p=argparse.ArgumentParser();p.add_argument('--root',type=P,required=True);p.add_argument('--out',type=P,required=True);a=p.parse_args();O=a.out;O.mkdir(parents=True,exist_ok=True)
def table(n,head,rows):
 with (O/n).open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head);w.writerows(rows)
def rows(b):return list(csv.DictReader(io.StringIO(b.decode()),delimiter='\t'))
checks=[];pins=[]
class Arc:
 def __init__(self,label,b):
  self.label=label;self.b=b;self.z=zipfile.ZipFile(io.BytesIO(b));assert self.z.testzip() is None,label
  self.files=[n for n in self.z.namelist() if not n.endswith('/')];assert len(set(self.files))==len(self.files);assert all(not n.startswith('/') and '..' not in P(n).parts for n in self.files)
 def one(self,n):
  q=[x for x in self.files if x==n or x.endswith('/'+n)];assert len(q)==1,(self.label,n,q);return q[0]
 def get(self,n):return self.z.read(self.one(n))
 def check(self,manifest,base=None,missing=False,complete=False):
  n=self.one(manifest) if manifest not in self.files else manifest
  pref=n.rsplit('/',1)[0]+'/' if '/' in n else ''
  if base is not None:pref=base
  seen=set();passed=absent=0
  for l in self.z.read(n).decode().splitlines():
   if not l.strip():continue
   h,x=l.split(maxsplit=1);x=x.lstrip('*').removeprefix('./');y=pref+x;assert y not in seen;seen.add(y)
   if y not in self.files:
    assert missing,(self.label,n,y);checks.append((self.label,n,y,h,'','NOT_SUPPLIED'));absent+=1;continue
   actual=H(self.z.read(y));assert actual==h,(self.label,y,h,actual);checks.append((self.label,n,y,h,actual,'PASS'));passed+=1
  if complete:assert seen==set(self.files)-{n},(self.label,'coverage')
  return passed,absent
 def child(self,n,label=None):return Arc(label or n,self.get(n))
 def pin(self,n):
  b=self.get(n);pins.append((self.label,n,H(b),len(b)));return b
expected={
'PT019-R06-SUPPLY.zip':'70d19c72a40a3097cc25bbf04bf3bc5cd8d6368e85dc69c8a792e195f49d2cd4',
'PT019-M2-SWEEP-R06.zip':'3d094a837ab921610b8cc08764b2362bb9fc8c4f909ab942036c138517cdcc2d',
'PT019-M2-SWEEP-RESUME.zip':'7b5fbd9d68422d8771b3dc31b5d0828d13e7e280c5e2e840633d211053b111c8',
'PT019-M2-SWEEP-R04.zip':'3345a750809b264e852aeb133b010787451995e6faf7862c2056397cd10405e4',
'pt019_resume/sources/PT019-Q173-GPT-C-T3-FINAL.zip':'9e716147c23ff6600aa1ebff55fc7916d4d12cbec3d343f44b84354e2b2ebb29'}
def ext(n):
 b=(a.root/n).read_bytes();assert H(b)==expected[n],n;pins.append(('external',n,H(b),len(b)));return Arc(n,b)
s=ext('PT019-R06-SUPPLY.zip');assert s.check('SHA256SUMS.txt',complete=True)==(22,0);assert s.check('q185/SHA256SUMS')==(4,0);assert s.check('q186/SHA256SUMS')==(8,0);assert s.check('q222/SHA256SUMS',base='',missing=True)==(3,6)
r06=ext('PT019-M2-SWEEP-R06.zip');assert r06.check('SHA256SUMS',complete=True)==(23,0)
r04=ext('PT019-M2-SWEEP-R04.zip');assert r04.check('SHA256SUMS',complete=True)==(19,0)
resume=ext('PT019-M2-SWEEP-RESUME.zip');assert resume.check('SHA256SUMS.txt',complete=True)==(6,0)
v2=resume.child('PT019-M2-SWEEP-LIST.zip');assert H(v2.b)=='99844875a0b46c231b28a26701472028070ad560f41d3ffc58b6c9ac033e4ba9';v2.check('SHA256SUMS',complete=True)
frozen=[]
for line in v2.get('PT019-M2-SWEEP-LIST.md').decode().splitlines():
 if re.match(r'^\| S\d{3} \|',line):frozen.append([x.strip() for x in line.split('|')[1:-1]][:4])
assert [r[0] for r in frozen]==[f'S{i:03}' for i in range(1,89)];assert all(r[1]=='M2 今日 12-11' for r in frozen[29:34]);table('frozen_rows.tsv',['id','row','cell','color'],frozen[29:34])
t3=ext('pt019_resume/sources/PT019-Q173-GPT-C-T3-FINAL.zip');t3.check('SHA256SUMS',complete=True);cp04=t3.child('PT019-Q173-GPT-C.zip');cp04.check('SHA256SUMS',complete=True);cp03=cp04.child('PT019-Q173-GPT-C-CP03.zip');cp03.check('SHA256SUMS',complete=True);cp02=cp03.child('PT019-Q173-GPT-C-CP02.zip');cp02.check('SHA256SUMS',complete=True);f5z=cp04.child('PT008-TFN-F5-INT-v1.0.zip');f5z.check('SHA256SUMS',complete=True)
# Q185 supplied excerpts, all 15 tables and exact source block vs nested frozen bytes.
text=s.pin('q185/PT019-Q185-TABLES.md').decode();comparison=[]
for m in re.finditer(r'^## ([^\n]+)\n(?:SHA-256 ([0-9a-f]{64})\n)?```(?:tsv|python)\n(.*?)\n```',text,re.M|re.S):
 name,h,body=m.groups();data=(body+'\n').encode()
 if h is None:
  assert 'f5int.py' in name;h=re.search(r'SHA-256 ([0-9a-f]{64})',name).group(1);src=f5z.pin('f5int.py');name='F5INT/f5int.py'
 else:
  arc=cp02 if 'CP02/' in name else cp04;src=arc.pin(name.split('/')[-1])
 assert H(data)==h and data==src,(name,H(data),h,H(src));comparison.append((name,h,H(src),len(data),'MATCH'))
assert len(comparison)==16;table('q185_excerpt_pins.tsv',['excerpt','declared_sha','frozen_sha','bytes','status'],comparison)
# Verify all seven groups and Q185 separately reported coefficients by direct scalar evaluation.
fr=rows(cp04.get('f5_core_primitives.tsv'));coeff=[tuple(map(int,r['cost_coeff_c0_to_c4'].split(','))) for r in fr];assert len(coeff)==7
q185=s.pin('q185/a05/PT019-Q185-A05.md').decode();readcoeff=[]
for l in q185.splitlines():
 if re.match(r'  1\.[1-7] ',l):
  z=re.search(r'系数 ([0-9,]+)。',l)
  if not z:z=re.search(r'系数 ([0-9,]+)',l)
  assert z,l;readcoeff.append(tuple(map(int,z.group(1).split(','))))
assert readcoeff==coeff
assert tuple(map(sum,zip(*coeff)))==(13146745,8542364,1851824,133952,0)
A=lambda x:x+1;M=lambda x,y:(x+1)*(y+1);G=lambda k:(2*k+1)*M(k,k);phi=lambda b:32*b**3+116*b*b+148*b+64
res=[]
for v in (1,2,3,4,32,128):
 h=4*v+16;z=v+2;i=4*z+16;inv=(2*z+4)*(4*M(i,i)+8*A(i));vals=[20*G(h),(2*v+1)*M(h,h),(2*v+4)*M(h,h),2*inv,256*M(h,h),512*A(h),512*phi(2*v+8)]
 for j,(c,val) in enumerate(zip(coeff,vals),1):
  assert val==sum(x*v**k for k,x in enumerate(c));res.append((v,j,val,'MATCH'))
 assert sum(vals)==sum(x*v**k for k,x in enumerate(map(sum,zip(*coeff))))
table('f5_scalar_checks.tsv',['v','group','value','status'],res)
# Q186 GAP-03 counterexample to literal reading, not source: execute pinned F5 exact.
ns={'__name__':'frozen_f5'};exec(compile(f5z.get('f5int.py'),'frozen_f5int.py','exec'),ns)
assert ns['v5'](1)==0
f=ns['F5int'] if 'F5int' in ns else ns['F5']
br,den,num,strict,qs=f([1,2,5]);cert=F(num,den);assert cert==F(6,25) and ns['ok']([1,2,5],cert);assert 5*5**ns['v5'](1)==5
# broader arithmetic checks, not new all-domain proof.
for u in range(1,1001):assert 5*5**ns['v5'](u)<=5*u
table('f5_gap03.tsv',['u','V0','n','certificate','status'],[(1,5,5,str(cert),'MATCH; local exact F5')])
# Qwen rows vs explicit Q222 enumerated decisions; don't treat acceptance as closure.
qw=s.pin('q186/a10/PT019-Q186-A10.md').decode();q222=s.pin('q222/a00/PT019-Q222-A00.md').decode();qrows=[l for l in qw.splitlines() if re.match(r'^\| GAP-\d\d',l)];assert len(qrows)==14
part=q222.split('6. Qwen Q186-A10:',1)[1];rr=re.findall(r'^ (\d\d) (.*)$',part,re.M);assert [x for x,_ in rr]==[f'{j:02}' for j in range(1,15)]
table('q186_q222_mapping.tsv',['id','original_qwen_row','q222_ruling'],[(f'GAP-{n}',qrows[j],r) for j,(n,r) in enumerate(rr)])
# Q185 top/entry widths and field semantics, independent arithmetic from pinned tables.
top=rows(cp02.get('top_heights.tsv'));lay=rows(cp02.get('family_height_layers.tsv'));ht=rows(cp02.get('hnf_height_cost.tsv'));ent=[]
for n,dims in [(6,4),(7,5)]:
 for d in range(1,dims+1):
  r=next(x for x in top if x['route']==f'{n}.{d}.LH');l=next(x for x in lay if x['N']==str(n) and x['dim_L']==str(d));assert r['family_A_bits']==l['A_bits'] and r['x_bits_offset_from_b']==l['x_bits_offset_from_b'];ent.append((n,d,l['r'],l['A_bits'],l['x_bits_offset_from_b'],l['L_bits'],'MATCH'))
assert [int(r[3]) for r in ent]==[17,74,279,279,17,77,289,20,20];table('q185_entry_widths.tsv',['N','dim','rank','A_bits','x_offset','L_bits','status'],ent)
assert 954**2==910116 and (954**2).bit_length()==20
assert all(int(r['raw_input_bits'])==1053 and int(r['output_bits'])==20 for r in ht if r['route'].endswith('.LH'))
assert next(x for x in top if x['route']=='7.1.LH')['rank2_raw_w_bits']=='-';l=next(x for x in lay if (x['N'],x['dim_L'],x['r'])==('7','1','3'));assert l['rank2_raw_w_bits_if_next_or_endpoint']=='2783'
# S030/S032/S033: only aggregate numerical reconciliation from readable Q194 report,
# Q201 relay and frozen v2 register, not individual station IDs or new execution.
counts=[('Q190 original partition',156+475+227,858),('Q190 GAP types',sum([64,116,97,148,7,43]),475),('Q194 ABCD',268+69+95+43,475),('Q194 TEST_MATCH split',117+19+19+1,156),('Q194 A split',16+4+248,268),('Q194 BCD residual',69+95+43,207),('Q201 B groups',sum([20,15,8,8,7,6,1]),65),('Q201 B with Q197',65+4,69),('Q201 Fraction logical objects',642+1845,2487)]
assert all(a==b for _,a,b in counts);table('coverage_aggregate_checks.tsv',['claim','computed','reported','status'],[(n,a,b,'MATCH; aggregate only') for n,a,b in counts]+[('D43 directed receipts per v2',42,42,'REGISTER ONLY; raw receipt absent'),('473 OPEN per v2',473,473,'REGISTER ONLY; no row-level reconciliation; do not subtract 42')])
# S031/S034: independent exact re-evaluation of Q194 equations (same conditional model as R04).
route=rows(cp04.get('route_components.tsv'));total=rows(cp04.get('total_candidates.tsv'));coef=lambda r:tuple(map(F,r['exact_coeff_c0_to_c4'].split(',')));add=lambda seq:tuple(map(sum,zip(*seq)));cm=lambda seq:tuple(map(max,zip(*seq)));fmt=lambda seq:','.join(map(str,seq))
params=[];cost=[];new=[];old=[]
for dim in range(1,6):
 e={1:1342,2:1112,3:1059}.get(dim);HH=2**e if e is not None else 954**2;h=HH.bit_length();k=e+6 if e is not None else 26;L=2*HH;S=12*HH;T=12*S*S+24*S+24;N6=min(T,2**(2*e+9)-1) if e is not None else T;U=h+k+1;qg=4*h+k+10;qa=max(qg,161) if e is None else qg;nd=5 if e is not None else 4
 assert (h,k,qg,qa)==[(1343,1348,6730,6730),(1113,1118,5580,5580),(1060,1065,5315,5315),(20,26,116,161),(20,26,116,161)][dim-1]
 if e is None:assert (42*L*(14*HH**2)**3).bit_length()==157 and (2**160).bit_length()==161
 params.append((dim,e if e is not None else '-',HH,h,k,S,T,N6,U,qg,qa,nd,216*T+25))
 p0=((10129792*h+68610158)*h+156550939)*h+120240924;p1=((10084608*h+68328480)*h+155953320)*h+119806920;p2=((5042304*h+34164240)*h+77976660)*h+59903460;prep=p0+S*(p1+S*p2)
 d=2*h+4;p=d+k;z=p+1;w=qg+2*d;tp=qg+3*k+4
 read=(16*k**3+86*k**2+151*k+87)+N6*(48*phi(p)+32*phi(z))+(35*phi(z)+phi(qg)+2*phi(d)+4*phi(w)+3*phi(tp)+phi(tp+1))
 dom=G(k)+A(k)+12*M(h,k)+6*A(h+k)+12*A(U);pad=2*M(k,k);ok=14*A(qa)+12*M(qa,U)+12*M(qa+U,qa)+6*M(3,qa)+6*A(qa+3);mins=12*M(qa,U)+12*M(qa+U,qa)+17*A(qa)+M(3,qa)+A(qa+3)
 only=prep+read+dom+pad+ok;shared=(nd-1)*ok+mins;full=only+shared;assert full==prep+read+dom+pad+nd*ok+mins
 r=[x for x in route if x['N']=='7' and x['dim_L']==str(dim)];Q=add(map(coef,r));lrow=[x for x in r if x['component']=='LR2-SQ formula and integer closure'];assert len(lrow)==1;Lcoef=coef(lrow[0]);B=tuple(x-y for x,y in zip(Q,Lcoef));assert all(x>=0 for x in B) and Q==coef(next(x for x in total if x['N']=='7' and x['dim_L']==str(dim)));old.append(Q);n=tuple(x+y for x,y in zip(B,cm([Lcoef,(F(full),0,0,0,0)])));new.append(n)
 orig=rows(r04.get('p7_q194_recalc.tsv'))[dim-1];assert int(orig['R7_only'])==only and int(orig['shared'])==shared and int(orig['R7_full'])==full and tuple(map(F,orig['new_exact'].split(',')))==n
 st=str(full);assert (len(st),st[:7])==[(827,'1708607'),(688,'3270134'),(656,'3483001'),(25,'7980306'),(25,'7980306')][dim-1]
 cost.append((dim,prep,read,dom,pad,ok,mins,only,shared,full,fmt(n),len(st),st[:7],'MATCH exact R04; reported Q194 truncated'))
assert cm(old)==coef(next(x for x in total if x['N']=='7' and x['dim_L']=='max'));ceil=tuple(math.ceil(x) for x in cm(new));assert ceil[1:]==(7966733117423468940,71635255342635235,491894525747762,1048281902100)
assert str(ceil[0])[:7]=='1708607' and len(str(ceil[0]))==827
table('r7_parameters.tsv',['dim','e','H','h','k','S','T','N6','U','qgeom','qaccept','ok_count','control_candidate_OPEN'],params)
table('r7_costs.tsv',['dim','prep','read','dom','pad','ok','minsafe','R7_only','shared','full','new_exact','digits','leading7','status'],cost)
table('r7_global.tsv',['exact_c0_to_c4','ceil_c0_to_c4','status'],[(fmt(cm(new)),fmt(ceil),'exact R04 family agreement; Q194 report c0 truncated and c1..4 exact')])
table('manifest_verification.tsv',['archive','manifest','member','expected_sha','actual_sha','status'],checks);table('source_pins.tsv',['archive','member','sha','bytes'],pins)
print('Manifest records:',len(checks),'PASS:',sum(r[-1]=='PASS' for r in checks),'NOT_SUPPLIED:',sum(r[-1]=='NOT_SUPPLIED' for r in checks));print('Q185 16/16 byte matched; 42/42 scalar F5; 9/9 entry widths; Q186 14/14 mapped; F5 6/25 local; G6 aggregates 9/9; R7 5/5 exact R04, Q194 reported digits and c1..4 ceilings match. No new chain replay.')
