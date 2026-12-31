import zipfile,hashlib,sys
from pathlib import Path
B=Path(__file__).resolve().parent.parent
F=[('q201/PT019-Q201.md','PT019-Q201.md')]
for f in ['PT019-Q199-GPT-C.md','summary.tsv','increment_summary.tsv','increment_65.tsv','dom7_rank_contract.tsv','HESPER-VERIFY.md']:
  F.append(('q199/gptc-s1/'+f,'q199-s1/'+f+('.txt' if f.endswith('.tsv') else '').replace('HESPER','HESPER')))
for f in ['PT019-Q200-A02.md','b65_A02_319_q200.tsv','lem200.out','rb200.out','HESPER-VERIFY.md']:
  F.append(('q200/a02/'+f,'q200-a02/'+f+('.txt' if f.endswith('.tsv') else '')))
out=Path(sys.argv[1])
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
  for s,d in F:
    i=zipfile.ZipInfo(d,(2026,12,11,7,20,0));i.compress_type=zipfile.ZIP_DEFLATED;z.writestr(i,(B/s).read_bytes())
print(hashlib.sha256(out.read_bytes()).hexdigest())
