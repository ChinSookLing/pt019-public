import csv, hashlib, io, pathlib, posixpath, subprocess, sys, tempfile, zipfile
R=pathlib.Path(__file__).resolve().parent
D=R/'result';D.mkdir(exist_ok=True)
def sha(b):return hashlib.sha256(b).hexdigest()
def table(name, cols, rows):
 with (D/name).open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(cols);w.writerows(rows)
def tsv(z,n):return list(csv.DictReader(io.StringIO(z.read(n).decode()),delimiter='\t'))
inputs={
 'PT019-M2-SWEEP-LIST.zip':'99844875a0b46c231b28a26701472028070ad560f41d3ffc58b6c9ac033e4ba9',
 'PT019-GPTC-MC-SUPPLY.zip':'4f1b70645bb0a2aa2f4a38523925698e6c30a0ce441aa36c3af9dacf2eeb0269',
 'PT019-Q184-GPT-C.zip':'cffe816f3d4983bf838627e3ce72382a64cb84d4e6ada21d2b14a56e2559f716',
 'PT019-Q199-GPT-C-T6-FINAL.zip':'45ad95492e1d624ef3d744002d86e3126edae0a4bfc4a32fa2ff7dc9bf4cc364'}
zs={}; checked=[]
for name,h in inputs.items():
 p=R/'inputs'/name; assert sha(p.read_bytes())==h,name
 z=zipfile.ZipFile(p);assert z.testzip() is None;zs[name]=z
 manifests=[n for n in z.namelist() if n.rsplit('/',1)[-1]=='SHA256SUMS' and len(n.split('/'))<=2]
 assert len(manifests)==1,(name,manifests)
 for manifest in manifests:
  for line in z.read(manifest).decode().splitlines():
   if not line.strip():continue
   e,f=line.split(maxsplit=1);f=f.lstrip('*'); path=posixpath.normpath(posixpath.join(posixpath.dirname(manifest),f));actual=sha(z.read(path));assert actual==e,(name,path)
   checked.append([name,manifest,path,e,actual,'MATCH'])
table('manifest_verification.tsv',['archive','manifest','member','expected','actual','status'],checked)
sweep=zs['PT019-M2-SWEEP-LIST.zip'];sname=next(n for n in sweep.namelist() if n.endswith('PT019-M2-SWEEP-LIST.md'))
rows=[x.strip().strip('|').split('|') for x in sweep.read(sname).decode().splitlines() if x.startswith('| S')];rows=[[c.strip() for c in x] for x in rows];assert [r[0] for r in rows]==[f'S{i:03d}' for i in range(1,89)]
assert rows[0][1]==rows[1][1] and rows[2][1]!=rows[0][1]
table('frozen_row.tsv',['id','row','cell','original_color'],[r[:4] for r in rows[:2]])
q=zs['PT019-Q184-GPT-C.zip']; prefix='PT019-Q184-GPT-C/inputs/q184/'
q178_manifest=[]
for line in q.read(prefix+'INPUT_SHA256SUMS').decode().splitlines():
 e,f=line.split(maxsplit=1);actual=sha(q.read(prefix+f));assert e==actual;q178_manifest.append([f,e,actual,'MATCH'])
table('q178_input_verification.tsv',['member','expected','actual','status'],q178_manifest)
v10=q.read(prefix+'chain6_v10.py');assert sha(v10)=='33ab17e79e666543dcdce9a5928b38540bc546a7b74b5d80d7006d7f38bf7f60'
with tempfile.TemporaryDirectory() as td:
 p=pathlib.Path(td)
 for f in ['mk_v10.py','chain6_v9.py']:(p/f).write_bytes(q.read(prefix+f))
 rebuild=[]
 for r in (1,2):
  out=p/f'generated{r}.py';subprocess.run([sys.executable,'-I','-B',str(p/'mk_v10.py'),str(p/'chain6_v9.py'),str(out)],check=True);assert out.read_bytes()==v10;rebuild.append([r,sha(out.read_bytes()),'MATCH'])
table('v10_rebuild.tsv',['run','sha256','status'],rebuild)
t=zs['PT019-Q199-GPT-C-T6-FINAL.zip']; old=dict((f,e) for e,f in [line.split(maxsplit=1) for line in q.read(prefix+'OUT.sha256').decode().splitlines()]);assert len(old)==30
compare=[]
for r in (1,2):
 for f,e in sorted(old.items()):
  case=f.split('.')[0];member=f'result/raw/{r}/{case}/{f}';actual=sha(t.read(member));assert actual==e,(member,e,actual);compare.append([r,case,f,e,actual,'MATCH'])
table('v10_receipt_comparison.tsv',['archived_round','case','file','Q178_expected_sha','actual_T6_v10_U2_sha','status'],compare)
bind=tsv(t,'result/binding_calls.tsv');assert len(bind)==14
for b in bind:
 assert int(b['rc'])==0 and int(b['actual_calls'])==int(b['expected_calls']);assert int(t.read(f"result/raw/{b['run']}/{b['case']}/RC"))==0
assert sum(int(b['actual_calls']) for b in bind)==12308
certs=tsv(t,'result/closed_certificates.tsv');assert len(certs)==14713
from collections import Counter
count=Counter(); uniq=set()
for c in certs:
 n=int(c['N']);u=tuple(map(int,c['u'].split(',')));a=int(c['a']);d=int(c['D']);assert 0<a<d and all(n*min(a*v%d,d-a*v%d)>=d for v in u),c
 count[(n,c['record_scope'])]+=1;uniq.add((n,u,a,d))
assert len(uniq)==13449
table('certificate_recheck.tsv',['N','scope','records','integer_check'],[[n,s,c,'TEST'] for (n,s),c in sorted(count.items())])
table('summary.tsv',['check','count','status'],[['archive_outer_sha',len(inputs),'MATCH'],['archive_manifest_entries',len(checked),'MATCH'],['Q178_input_manifest_entries',len(q178_manifest),'MATCH'],['v10_generator_rebuilds',2,'MATCH'],['T6_archived_rounds_exit_zero',len(bind),'MATCH'],['T6_archived_Q178_output_SHA',len(compare),'MATCH'],['T6_umn_v2_calls_archived',12308,'MATCH'],['certificate_records_rechecked',len(certs),'TEST'],['distinct_certificate_tuples',len(uniq),'TEST']])
print('manifest',len(checked),'Q178',len(q178_manifest),'cert N6',sum(c for (n,s),c in count.items() if n==6),'N5',sum(c for (n,s),c in count.items() if n==5),'outputs',len(compare))
