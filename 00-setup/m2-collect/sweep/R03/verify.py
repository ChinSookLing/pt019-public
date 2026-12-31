"""R03: review of existing evidence only; reproduce v1 in temporary copies."""
import csv, hashlib, io, json, pathlib, re, subprocess, sys, tempfile, zipfile
ROOT=pathlib.Path(__file__).resolve().parent
BASE=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'inputs'
if not BASE.exists() and (ROOT.parent/'PT019-M2-SWEEP-LIST.zip').exists(): BASE=ROOT.parent
OUT=ROOT/'result'; OUT.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def tsv(name,head,rows):
 with (OUT/name).open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head);w.writerows(rows)
archives={}; v=[]
for ln in (ROOT/'INPUT_SHA256SUMS').read_text().splitlines():
 h,n=ln.split(maxsplit=1); data=(BASE/n).read_bytes(); assert sha(data)==h,n
 z=zipfile.ZipFile(io.BytesIO(data));assert z.testzip() is None,n
 manifests=[x for x in z.namelist() if pathlib.PurePosixPath(x).name=='SHA256SUMS']
 # Only the outer delivery manifest, not nested archives or subordinate manifests.
 m=min(manifests,key=lambda p:p.count('/')); parent=pathlib.PurePosixPath(m).parent
 cnt=0
 for row in z.read(m).decode().splitlines():
  if not row.strip():continue
  expected,rel=row.split(maxsplit=1); rel=rel.lstrip('*'); path=str(parent/pathlib.PurePosixPath(rel))
  assert sha(z.read(path))==expected,(n,path);cnt+=1
 archives[n]=z;v.append([n,h,m,cnt,'TEST'])
tsv('input_verification.tsv',['archive','sha256','outer_manifest','entries','status'],v)
def get(n, suffix):
 z=archives[n]; matches=[p for p in z.namelist() if p==suffix or p.endswith('/'+suffix)];assert len(matches)==1,(n,suffix,matches)
 return z.read(matches[0])
L='PT019-M2-SWEEP-LIST.zip';V='PT019-Q162-GPT-C-DELIVERY-v1.zip';C='PT019-Q166-GPT-C-CP01.zip';S='PT019-GPTC-MC-SUPPLY.zip';Q='PT019-Q248-GPTC.zip'
board=get(L,'PT019-M2-SWEEP-LIST.md').decode(); cells={}
for line in board.splitlines():
 if re.match(r'^\| S\d{3} \|',line):
  cols=[x.strip() for x in line.strip('|').split('|')];cells[cols[0]]=cols[1:4]
assert len(cells)==88
keys=['S004','S005','S006'];tsv('frozen_row.tsv',['cell','row','label','original_state'],[[k,*cells[k]] for k in keys])
q148=get(V,'inputs/docs/PT019-Q148-A00.md').decode();q141=get(V,'inputs/docs/PT019-Q141-A03.md').decode();pt=get(V,'inputs/docs/PT019-M2-PATHTABLE-v1.3.md').decode();q166=get(C,'inputs/docs/PT019-Q166-A00.md').decode();q248=get(Q,'PT019-Q248-GPTC.md').decode();q253=get(S,'PT019-Q253-CARD.md').decode()
assert 'Q147 将 LR2-SQ 定向覆盖记 9/9，闭整数坐标 45/45' in q148
assert 'Q151-A00 §(d)' in pt and '九例' in pt and '最小余量 +1、等号 0' in pt
assert '接受 Q162 首项为独立实算 TEST' in q166 and '原 TEST 表保留' in q166
assert 'Neither is a proved full B_d bound' in q248 and '189-row route table' in q248
assert 'q199/gptc-*, q248' in q253
# Preserve the literal records; summaries are attributed rather than described as new executions.
refs=[]
for n,p,needle in [(V,'inputs/docs/PT019-Q148-A00.md','依 Q147'),(V,'inputs/docs/PT019-M2-PATHTABLE-v1.3.md','| 6.2 |'),(V,'inputs/docs/PT019-Q148-A00.md','接受 Q141'),(V,'inputs/docs/PT019-Q139-A00.md','签 Q133 §1'),(C,'inputs/docs/PT019-Q166-A00.md','接受 Q162'),(C,'inputs/docs/PT019-Q166-A00.md','α 的取值'),(Q,'PT019-Q248-GPTC.md','Neither is a proved full B_d bound'),(S,'PT019-Q253-CARD.md','GPT-C 位成本表 v1')]:
 b=get(n,p); matches=[(i,line) for i,line in enumerate(b.decode().splitlines(),1) if needle in line];assert matches,(p,needle)
 for i,line in matches: refs.append([n,p,sha(b),i,line])
tsv('source_receipts.tsv',['archive','member','member_sha','line','literal_record'],refs)
# Source line pins for actual historical entry. The original binding itself remains Q141/Q148 TEST.
pins=[]
for p,line,needle in [('inputs/src/cl6/chain6_v7.py',525,'Bl[:R12DROP]'),('inputs/src/cl6/chain6_v7.py',526,'M.int_kernel(three, n)'),('inputs/src/cl6/chain6_v7.py',528,'certify2(u, A, x)'),('inputs/src/cl6/chain6_v7.py',529,'M.ok_closed'),('inputs/src/cl6/chain6_v7.py',540,'M.int_kernel(Bl, n)'),('inputs/src/cl7/dispatch7.py',40,'g7.int_kernel(Bl, 6)'),('inputs/src/cl7/g2cl7.py',137,'g7.int_kernel'),('inputs/src/frozen_q058/g7.py',172,'int_kernel'),('inputs/src/cl7/threefcl7.py',38,'g7.int_kernel(four, 6)'),('inputs/src/frozen_q058/m2_first.py',127,'def int_kernel'),('inputs/src/frozen_q058/g7.py',83,'def int_kernel')]:
 b=get(V,p);actual=b.decode().splitlines()[line-1];assert needle in actual,(p,line,actual);pins.append([p,sha(b),line,actual])
tsv('source_pins.tsv',['member','sha256','line','code'],pins)
# Independent literal subtotal audit. Extract the printed counts from the exact Q141 tables.
parts=q141.split('## 4 · 自然覆盖')[1].split('## 5 · 定向补测');p4=parts[0];p5=parts[1].split('## 6 · 余量')[0]
natural={}
for l in p4.splitlines():
 if l.startswith('| CL'):
  cs=[x.strip() for x in l.strip('|').split('|')]
  numbers=[int(x.replace(',','')) for x in re.findall(r'\d[\d,]*',cs[1])];natural[cs[0]]=numbers
assert len(natural)==11,natural
counts=[]
for k,ns in natural.items():counts.append([k,'Q141 §4',','.join(map(str,ns)),sum(ns)])
v7=sum(sum(ns) for k,ns in natural.items() if k.startswith('CL6 v7'))
v7c=sum(sum(ns) for k,ns in natural.items() if k.startswith('CL7'))
assert '30,916 次' in q141 and '18,692 次' in q141 and '5,322 次' in q141
ndir=0
for l in p5.splitlines():
 if l.startswith('| zero:') or l.startswith('| zero：') or any(l.startswith('| '+x) for x in ('signed：','tierH：','tierH-beyond：','tier1：')):
  cs=[x.strip() for x in l.strip('|').rsplit('|',3)];ns=[int(re.match(r'[\d,]+',cs[i])[0].replace(',','')) for i in (1,2)];ndir+=sum(ns);counts.append([cs[0],'Q141 §5',','.join(map(str,ns)),sum(ns)])
tsv('q141_subtotals.tsv',['printed_row','location','counts','sum'],counts)
agg=[['CL6 v7',30916,v7,v7-30916],['CL7 v4',18692,v7c,v7c-18692],['directed detailed',5322,ndir,ndir-5322]]
assert [x[3] for x in agg]==[0,30,-9],agg
tsv('q141_aggregate_differences.tsv',['scope','reported','sum_of_printed_rows','delta'],agg)
# Directly compare Q166's common-box recurrence table against historical v1 U-width entries.
ks=list(csv.DictReader(io.StringIO(get(V,'kernel_summary.tsv').decode()),delimiter='\t'));comp=list(csv.DictReader(io.StringIO(get(C,'q162_q160_compare.tsv').decode()),delimiter='\t'));cross=[]
for r in comp:
 m,b,R=[int(r[k]) for k in ('m','B','R')];rows=[x for x in ks if [int(x[k]) for k in ('m','B','k','R')]==[m,b,R,R]];assert len(rows)==1
 U=int(rows[0]['U']);assert U==int(r['original_q162_U_bits']);cross.append([m,b,R,r['alpha_origin'],U,r['original_q162_U_bits'],'TEST'])
tsv('q162_q166_crosscheck.tsv',['m','B','R','alpha_origin','original_v1_U','q166_v1_U','status'],cross)
# Original v1 generator, isolated copies. Compare full generated TSVs to each original.
replay=[]
for i in (1,2):
 with tempfile.TemporaryDirectory(prefix='r03-v1-') as td:
  archives[V].extractall(td);d=pathlib.Path(td)/'PT019-Q162-GPT-C-v1'
  p=subprocess.run([sys.executable,'-I','-S','-B','recalc.py'],cwd=d,capture_output=True,timeout=120)
  assert p.returncode==0,p.stderr.decode();assert not p.stderr
  (OUT/f'v1_run{i}.stdout').write_bytes(p.stdout)
  for fname in ('bounds.tsv','kernel_summary.tsv','replay.tsv'):
   orig=get(V,fname);new=(d/fname).read_bytes();assert orig==new,(i,fname)
   replay.append([i,fname,len(orig.splitlines())-1,sha(orig),sha(new),'TEST'])
assert (OUT/'v1_run1.stdout').read_bytes()==(OUT/'v1_run2.stdout').read_bytes()
tsv('v1_replay.tsv',['run','file','data_rows','expected_sha','actual_sha','status'],replay)
# Prior recommendations are read, not modified.
prior=[]
for n in ('PT019-M2-SWEEP-R01.zip','PT019-M2-SWEEP-R02.zip'):
 for r in csv.DictReader(io.StringIO(get(n,'result/sweep_decisions.tsv').decode()),delimiter='\t'): prior.append((r.get('cell',r.get('id')),r.get('recommended_code',r.get('proposal'))))
assert prior==[('S001','K'),('S002','T'),('S003','T')],prior
summary={'cells_reviewed_this_round':3,'prior':prior,'outer_manifests':len(v),'manifest_entries':sum(r[3] for r in v),'source_pins':len(pins),'q141_deltas':[x[3] for x in agg],'q162_q166_comparisons':len(cross),'v1_original_outputs_matched':len(replay),'v1_bounds_rows':replay[0][2],'python':sys.version.split()[0]}
(OUT/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(json.dumps(summary,ensure_ascii=False))
