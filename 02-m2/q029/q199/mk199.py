import os,zipfile,hashlib
B='/tmp/pt019a/02-m2/q029'
F=[('PT019-Q199.md',B+'/q199/PT019-Q199.md'),('q198/PT019-Q198.md',B+'/q198/PT019-Q198.md')]
for f in ['b65_A02_opus.tsv','b65_A05_deepseek.tsv','b65_A10_qwen.tsv','cl7chain_v4-src-7files.txt','split198.py']: F.append(('q198/'+f,B+'/q198/'+f))
for d in ['a02','a05','a10']:
    for f in sorted(os.listdir(B+'/q198/'+d)): F.append((f'q198/{d}/{f}',f'{B}/q198/{d}/{f}'))
F+= [('q196/b69_sites.tsv',B+'/q196/b69_sites.tsv'),('q194/gap_classification.tsv',B+'/q194/gptc-s2/gap_classification.tsv'),('q194/unobserved_triggers.tsv',B+'/q194/gptc-s2/unobserved_triggers.tsv'),
 ('q197/PT019-Q197-A00.md',B+'/q197/PT019-Q197-A00.md'),('q195/PT019-Q195-A00.md',B+'/q195/PT019-Q195-A00.md'),
 ('q188/q188_cp02_dedup_map.tsv',B+'/q188/batch/q188_cp02_dedup_map.tsv'),('q188/PT019-Q188-BATCH-R7CTL.md',B+'/q188/batch/PT019-Q188-BATCH-R7CTL.md')]
Q=B+'/srczip/Q058/A/q058'
for f in ['SHA256SUMS','g7.py','chain6.py','g1.py','g2.py','d4.py','zrd4.py','threef.py','umn.py','chain7.py','m2_first.py']: F.append(('frozen_q058/'+f,Q+'/'+f))
z=zipfile.ZipFile(B+'/q199/PT019-Q199-PACK.zip','w',zipfile.ZIP_DEFLATED)
for a,p in F:
    i=zipfile.ZipInfo(a,(2026,12,11,0,0,0)); i.external_attr=0o644<<16; i.compress_type=zipfile.ZIP_DEFLATED
    z.writestr(i,open(p,'rb').read())
z.close()
with zipfile.ZipFile(B+'/q199/PT019-Q199-PACK.zip') as z2: n=len(z2.namelist())
tmp=open(B+'/q199/PT019-Q199-PACK.zip','rb').read()
print(n,len(tmp))
