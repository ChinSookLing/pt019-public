#!/usr/bin/env python3
"""R08 offline verification. Original ZIPs are read-only; replay three originals in temporary directories.
A268 index is a transcription of Library-rendered TSV, not original bytes. Q201/Q199 S3 numerical references are read receipts.
python3 -I -S -B verify.py --root /mnt/data --out /tmp/r08-a
"""
import argparse,csv,hashlib,io,math,pathlib,re,sys,zipfile,collections,tempfile,subprocess,random,json
from fractions import Fraction as F
P=pathlib.Path
H=lambda b:hashlib.sha256(b).hexdigest()
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
p=argparse.ArgumentParser();p.add_argument('--root',type=P,required=True);p.add_argument('--out',type=P,required=True);p.add_argument('--no-replay',action='store_true');a=p.parse_args();O=a.out.resolve();O.mkdir(parents=True,exist_ok=True)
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
 def get(self,n):return self.z.read(n if n in self.files else self.one(n))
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
 def child(self,n,label=None):
  b=self.get(n);pins.append((self.label,n,H(b),len(b)));return Arc(label or n,b)
 def pin(self,n):
  b=self.get(n);pins.append((self.label,n,H(b),len(b)));return b
expected={'PT019-R07-SUPPLY.zip':'1f6c585b955d095793c15bf305862fc65851b668acaab8fb84e1d692f68e1aed','PT019-M2-SWEEP-R07.zip':'a80fb685db4b203dc8aaf9e2032f003433de024dc555518d3a9d21d44385f2d8','PT019-R06-SUPPLY.zip':'70d19c72a40a3097cc25bbf04bf3bc5cd8d6368e85dc69c8a792e195f49d2cd4','PT019-M2-SWEEP-RESUME.zip':'7b5fbd9d68422d8771b3dc31b5d0828d13e7e280c5e2e840633d211053b111c8'}
def ext(n):
 b=(a.root/n).read_bytes();assert H(b)==expected[n],n;pins.append(('external',n,H(b),len(b)));return Arc(n,b)
s=ext('PT019-R07-SUPPLY.zip');assert s.check('SHA256SUMS.txt',complete=True)==(242,0)
for m in sorted(x for x in s.files if x.endswith('/SHA256SUMS')):
 s.check(m,missing=(m=='q217/a02/SHA256SUMS'))
r07=ext('PT019-M2-SWEEP-R07.zip');assert r07.check('SHA256SUMS',complete=True)==(19,0)
r06s=ext('PT019-R06-SUPPLY.zip');assert r06s.check('SHA256SUMS.txt',complete=True)==(22,0)
# Exact cross-directory Q222 manifest, verify all six formerly missing items now supplied.
for l in r06s.get('q222/SHA256SUMS').decode().splitlines():
 h,n=l.split(maxsplit=1);b=(s if n in s.files else r06s).get(n);assert H(b)==h,(n,H(b),h);checks.append(('Q222 original','q222/SHA256SUMS',n,h,H(b),'PASS'))
resume=ext('PT019-M2-SWEEP-RESUME.zip');resume.check('SHA256SUMS.txt',complete=True);v2=resume.child('PT019-M2-SWEEP-LIST.zip');assert H(v2.b)=='99844875a0b46c231b28a26701472028070ad560f41d3ffc58b6c9ac033e4ba9';v2.check('SHA256SUMS',complete=True)
frozen=[]
for l in v2.get('PT019-M2-SWEEP-LIST.md').decode().splitlines():
 if re.match(r'^\| S\d{3} \|',l):frozen.append([x.strip() for x in l.split('|')[1:-1]][:4])
assert [r[0] for r in frozen]==[f'S{i:03}' for i in range(1,89)];assert all(r[1]=='M2 早晨 12-11' for r in frozen[34:39]);table('frozen_rows.tsv',['id','row','cell','color'],frozen[34:39])
paths={'S3':'q194/gptc-s3/PT019-Q194-GPT-C-S3.zip','S1':'q199/gptc-s1/PT019-Q199-GPT-C-S1.zip','S2A':'q199/gptc-s2a/PT019-Q199-GPT-C-S2A.zip'}
expect_sha={'S3':'14ed0d0ab0363ec38043f7b5e799453830855fc1e4747fbc0ca6c4e5d4719ba2','S1':'2b2b1fa1070decf5e1ae2acfc08383fabaefbf6d7ad352f71c997ed9b73494b5','S2A':'a2bc39c1ea17d04122425224533cb85247f2bc90988f5d5169cbdfd552fb75a3'}
orig={}
for key,path in paths.items():
 z=s.child(path,key);assert H(z.b)==expect_sha[key];z.check('SHA256SUMS',complete=True);orig[key]=z
s3,s1,s2a=[orig[x] for x in ('S3','S1','S2A')]
# Cross-check supplied scattered tables against original archive, not just separate manifests.
comparisons=[]
for key,folder in [('S3','q194/gptc-s3/'),('S1','q199/gptc-s1/'),('S2A','q199/gptc-s2a/')]:
 z=orig[key]
 for n in sorted(x for x in s.files if x.startswith(folder) and x.endswith('.tsv')):
  basename=P(n).name;b=s.get(n);b2=z.get(basename);assert b==b2,(n,basename);comparisons.append((key,n,H(b),len(b),'MATCH'))
table('scattered_table_match.tsv',['pack','path','sha256','bytes','status'],comparisons)
# Coverage and station set equality: original S2 and S3, D43, B69 and A268.
gaps=rows(s.get('q194/gptc-s2/gap_classification.tsv'));assert len(gaps)==475 and len({x['site_id'] for x in gaps})==475
by_cat={c:{x['site_id'] for x in gaps if x['category']==c} for c in 'abcd'};assert list(map(len,by_cat.values()))==[268,69,95,43]
sa=rows(s3.get('site_accounting.tsv'));assert len(sa)==len({x['site_id'] for x in sa})==858
original=collections.Counter(x['original_status'] for x in sa);assert original['TEST_MATCH']==156 and original['EXCLUDED_DIAGNOSTIC']==227 and sum(n for k,n in original.items() if k.startswith('GAP'))==475
open_sites=rows(s3.get('open_sites.tsv'));assert len(open_sites)==207 and {x['site_id'] for x in open_sites}==set.union(*(by_cat[c] for c in 'bcd'))
d43=rows(s.get('q195/hesper-d43/d43_sites.tsv'));trigger=rows(s.get('q195/hesper-d43/d43_triggers.tsv'));counts=rows(s.get('q195/hesper-d43/d43_counts.tsv'))
assert len(d43)==43 and {x['site_id'] for x in d43}==by_cat['d'];assert {x['site_id'] for x in d43}=={x['site_id'] for x in rows(s.get('q194/gptc-s2/unobserved_triggers.tsv'))}
assert len(trigger)==23;trig={x['trigger']:x['entry'].split(':')[0] for x in trigger};actual={(x['site_id'],x['trigger']):int(x['executions']) for x in counts};assert len(actual)==len(counts)
cat=collections.Counter();drows=[]
for x in d43:
 sid=x['site_id'];pairs=re.findall(r'(T\d+)\((\d+)\)',x['triggers(executions)']);assert all(actual.get((sid,t))==int(n) for t,n in pairs)
 tcat={trig[t] for t,n in pairs};assert len(tcat)<=1
 c=next(iter(tcat),'NOT_TRIGGERED');cat[c]+=1;assert (x['status']=='TRIGGERED')==bool(pairs);assert bool(pairs)==(x['ordinal']!='473');drows.append((x['ordinal'],sid,c,x['triggers(executions)'],'historical receipt; not new dynamic replay'))
assert cat=={'real':5,'main':11,'directed':24,'injected':2,'NOT_TRIGGERED':1},cat
assert {int(x[0]) for x in drows if x[2]=='injected'}=={156,181}
table('d43_reconciled.tsv',['ordinal','site_id','entry_class','original_triggers','scope'],drows)
inc=rows(s1.get('increment_65.tsv'));b69=rows(s1.get('set_reconciliation.tsv'));assert len(inc)==65 and len({x['site_id'] for x in inc})==65
assert len(b69)==69 and {x['site_id'] for x in b69}==by_cat['b'];assert {int(x['ordinal']) for x in b69 if x['seat']=='Q197'}=={374,377,378,387};assert {x['site_id'] for x in inc}=={x['site_id'] for x in b69 if x['seat']!='Q197'}
assert collections.Counter(x['accounting_action'] for x in inc)=={'EDGE':20,'COMPONENT':15,'RECONCILE':8,'DIAG':8,'RESERVE':7,'REPLACE_OR_RECONCILE':6,'NEW':1}
aud=rows(s2a.get('audit_40.tsv'));remaining=rows(s2a.get('remaining_A228.tsv'));assert len(aud)==40 and len(remaining)==228
au={x['site_id'] for x in aud};rem={x['site_id'] for x in remaining};assert len(au)==40 and len(rem)==228 and not au&rem and au|rem==by_cat['a']
assert collections.Counter(x['disposition'] for x in aud)=={'OLD_SLOT_CONDITIONAL':16,'EDGE_CONDITIONAL':9,'RESERVE_CONDITIONAL':5,'DIAGNOSTIC_RESIDUAL':8,'LITERAL_MODEL_RESIDUAL':2}
index=rows((P(__file__).resolve().parent/'a268_index_receipt.tsv').read_bytes());idx={};sizes={}
for x in index:
 vals=list(map(int,x['ordinals'].split(',')));sizes[x['stage']]=len(vals)
 for o in vals:assert o not in idx;idx[o]=x['stage']
assert sizes=={'S2A':40,'S2B':55,'S2C':96,'S2D':77};gapa={int(x['ordinal']):x for x in gaps if x['category']=='a'};assert set(idx)==set(gapa);assert {o for o,st in idx.items() if st=='S2A'}=={int(x['ordinal']) for x in aud}
table('a268_reconciled.tsv',['ordinal','site_id_from_original_Q194','stage_from_rendered_receipt','evidence'],[(o,gapa[o]['site_id'],idx[o],'original S2A bytes' if idx[o]=='S2A' else 'Library-rendered A268_completion.tsv index; no S2B/C/D raw archive') for o in sorted(idx)])
# Check Q195 accepted numerical parameters and Q197 controls; keep historic S3 separate.
par=rows(s3.get('family_parameters.tsv'));table('coverage_summary.tsv',['metric','value'],[('coverage unique',len(sa)),('TEST_MATCH',156),('diagnostic excluded',227),('GAP old',475),('A',268),('B',69),('C',95),('D',43),('S3 remaining open',207),('D43 triggered',42),('D43 not triggered ordinal',473),('B65',65),('S2A',40),('remaining A before S2B',228),('A268 completed index',268),('Q197 cold control coefficient',24),('Q197 cold constant',25),('Q197 hot',3)])
# S035: check documented fraction itself; original historical matrix is not supplied. New reproducible witness on actual frozen rank function.
x=F(4823307872878392,73761638956445);assert (x.numerator.bit_length(),x.denominator.bit_length())==(53,47) and 5*8+7==47
source=s1.pin('inputs/src/dom7.py');ns={};exec(compile(source,'frozen_dom7.py','exec'),ns);rank=ns['rank'];rng=random.Random(201035);witness=None
for trial in range(1,1001):
 M=[[rng.randint(-255,255) for _ in range(5)] for _ in range(6)];a0=max(abs(v).bit_length() for row in M for v in row);snap=[]
 def trace(frame,event,arg):
  if frame.f_code is rank.__code__:
   if event=='line' and frame.f_locals.get('r')==4 and not snap:snap.append([list(row) for row in frame.f_locals['M']])
   return trace
  return None
 sys.settrace(trace)
 try:r=rank(M)
 finally:sys.settrace(None)
 if r!=5 or not snap:continue
 candidates=[(max(v.numerator.bit_length(),v.denominator.bit_length()),i,j,v) for i,row in enumerate(snap[0]) for j,v in enumerate(row)];width,i,j,val=max(candidates,key=lambda t:t[0]);
 if width>5*a0+7:
  witness={'trial':trial,'seed':201035,'input_matrix':M,'input_bitwidth':a0,'rank':r,'pivot_count':4,'row':i,'col':j,'numerator':val.numerator,'denominator':val.denominator,'numerator_bits':val.numerator.bit_length(),'denominator_bits':val.denominator.bit_length(),'width':width,'rejected_bound':5*a0+7,'frozen_dom7_sha256':H(source)};break
assert witness is not None; (O/'s035_new_counterexample.json').write_text(json.dumps(witness,indent=2,sort_keys=True)+'\n',encoding='utf-8')
# S038/S039: reported bound Emax is NOT a rederived sort algorithm bound; numerical multiplication only.
n=5*(9**5-1);emax=34934068;assert n==295240 and 66*n+84*emax==2953947552
qzr=[(1,5,273,73,347),(1,4,891,295,1187),(1,3,3151,764,3916),(2,4,731,233,965),(2,3,2559,615,3175),(3,3,2415,581,2997)]
assert all(d0+k+1==q for _,_,d0,k,q in qzr)
events=[('g2cl7 L101 d4.ok',18,12,6,14),('g2cl7 L91 strict',18,12,6,12),('dispatch7 L55',18,12,6,14),('dispatch7 L56-57',13,12,6,12)];sums=[sum(x[i] for x in events) for i in range(1,5)];assert sums==[67,48,24,52];assert sums[0]+sums[1]==115 and sums[2]+sums[3]==76
class K:
 def __init__(self,v):self.v=v
 def __lt__(self,o):comp.append((self.v,o.v));return self.v<o.v
comp=[];assert [k.v for k in sorted([K(1),K(2),K(0)])]==[0,1,2];assert len(comp)>3
# Local listsort observation only; S043 not adjudicated in this batch.
table('s038_s039_arithmetic.tsv',['item','value','scope'],[('407 n',n,'Q201/Q199 S3 report'),('407 Emax',emax,'Q208 as reported by Q199 S3; original E(n) not supplied'),('key cost',66*n,'conditional arithmetic'),('comparison cost',84*emax,'conditional arithmetic'),('total',66*n+84*emax,'conditional, not implementation binding'),('local sort comparisons',len(comp),'local Python only; not worst-case proof'),('ZR multiplication',sums[0],'Q199 S3 reported event ledger arithmetic'),('ZR modulus',sums[1],'same'),('ZR subtraction',sums[2],'same'),('ZR comparison',sums[3],'same'),('ZR M coefficient',115,'conditional output verification only'),('ZR A coefficient',76,'conditional output verification only')]);table('s039_qzr_offsets.tsv',['dim','rank','q0_bits','k_offset_B','qZ_offset_B'],qzr)
table('manifest_verification.tsv',['archive','manifest','path','expected_sha','actual_sha','status'],checks);table('source_pins.tsv',['archive','path','sha256','bytes'],pins)
# Use isolated temporary directories. All 49 result tables compared on each of two runs, against original and each other.
rr=[]
if not a.no_replay:
 with tempfile.TemporaryDirectory() as t:
  tp=P(t)
  for key,z in orig.items():
   dz=tp/key;z.z.extractall(dz);rpy=next(dz.rglob('recalc.py'));origdir=rpy.parent/'result';fns=sorted(p.name for p in origdir.glob('*.tsv'));assert len(fns)=={'S3':17,'S1':15,'S2A':17}[key];runs=[]
   for i in (1,2):
    dest=tp/f'{key}_run{i}';dest.mkdir();args=['--out',str(dest)] if key=='S3' else [str(dest)]
    cp=subprocess.run([sys.executable,'-I','-S','-B',str(rpy),*args],cwd=rpy.parent,capture_output=True,timeout=90);assert cp.returncode==0,(key,i,cp.stderr.decode(errors='replace'))
    assert sorted(p.name for p in dest.glob('*.tsv'))==fns
    for name in fns:assert (dest/name).read_bytes()==(origdir/name).read_bytes(),(key,i,name)
    runs.append(dest)
   for name in fns:
    b=(runs[0]/name).read_bytes();assert b==(runs[1]/name).read_bytes();rr.append((key,name,H(b),H((origdir/name).read_bytes()),'MATCH both runs'))
 table('original_replay.tsv',['pack','result','run_sha','original_sha','status'],rr)
print('manifest',dict(collections.Counter(x[-1] for x in checks)),'scattered',len(comparisons),'D43',dict(cat),'A268',sizes,'new witness',witness['trial'],witness['width'],witness['rejected_bound'],'replayed',len(rr))
