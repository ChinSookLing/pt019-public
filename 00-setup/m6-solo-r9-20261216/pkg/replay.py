"""Offline integrity and exact output checks. Run from an extracted R9 folder."""
import hashlib, subprocess, sys, os, tempfile, zipfile
from pathlib import Path
if not __debug__:raise SystemExit('enable assertions')
os.chdir(Path(__file__).resolve().parent)
lines=Path('SHA256SUMS').read_text().splitlines()
for row in lines:
    h,name=row.split('  ',1)
    assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==h,name
print('sha256',len(lines),flush=True)
def check(script,output):
    r=subprocess.run([sys.executable,'-B',str(script)],stdout=subprocess.PIPE,check=True)
    data=Path(output).read_bytes()
    if r.stdout!=data:
        a=r.stdout.splitlines();b=data.splitlines()
        ix=next((j for j in range(min(len(a),len(b))) if a[j]!=b[j]),min(len(a),len(b)))
        raise SystemExit(f'{script}: first difference at line {ix+1}, {a[ix:ix+1]} vs {b[ix:ix+1]}')
    print(script,'identical',flush=True)
for name in ['archive_test','run9','paired9','audit_pair']:
    check(name+'.py',name+'.txt')
if '--full' in sys.argv:
    for name in ['equality9','audit9','budget9','spectral9','filter9','families9']:
        check(name+'.py',name+'.txt')
    with tempfile.TemporaryDirectory() as tmp,zipfile.ZipFile('PT019-A00-ASTRA-R09-GPTC-TEST.zip') as z:
        a=Path(tmp)/'audit.py'
        a.write_bytes(z.read('audit.py'))
        expected=Path(tmp)/'expected.txt'
        expected.write_bytes(z.read('run1.out'))
        assert expected.read_bytes()==z.read('run2.out')
        check(a,expected)
