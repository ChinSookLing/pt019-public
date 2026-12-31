import zipfile
B='/tmp/pt019a/02-m2/q029'
F=[('PT019-Q200.md',B+'/q200/PT019-Q200.md'),('cl7chain_v4-src-7files.txt',B+'/q198/cl7chain_v4-src-7files.txt'),('PT019-Q198-A10.md',B+'/q198/a10/PT019-Q198-A10.md'),('PT019-Q198-A02.md',B+'/q198/a02/PT019-Q198-A02.md')]
Q=B+'/srczip/Q058/A/q058'
for f in ['SHA256SUMS','g1.py']: F.append(('frozen_q058/'+f,Q+'/'+f))
z=zipfile.ZipFile(B+'/q200/PT019-Q200-PACK.zip','w',zipfile.ZIP_DEFLATED)
for a,p in F:
    i=zipfile.ZipInfo(a,(2026,12,11,0,0,0)); i.external_attr=0o644<<16; i.compress_type=zipfile.ZIP_DEFLATED
    z.writestr(i,open(p,'rb').read())
z.close()
