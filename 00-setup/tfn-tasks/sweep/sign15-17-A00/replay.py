"""Offline checks for PT-019 SWEEP 15..17. Python >= 3.9, with optional Lean 4.16.0."""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from hashlib import sha256
import os, sys, subprocess as sp, shutil, re
if not __debug__: raise RuntimeError('assertions required')
os.chdir(Path(__file__).resolve().parent)
def unpack(f,dest):
    with ZipFile(f) as z:
        for name in z.namelist():
            assert not Path(name).is_absolute() and '..' not in Path(name).parts
        z.extractall(dest)
def sums(base):
    files=(base/'SHA256SUMS').read_text().splitlines()
    for line in files:
        h,path=line.split(maxsplit=1); assert sha256((base/path.lstrip('*')).read_bytes()).hexdigest()==h
    return len(files)
def run(*cmd,wd=None,ref=None):
    data=sp.check_output(cmd,cwd=wd)
    if ref: assert data==Path(ref).read_bytes(),ref
    return data
def lean():
    arg=os.getenv('LEAN','lean')
    l=shutil.which(arg)
    assert l,'Need LEAN or lean on PATH'
    l=str(Path(l).resolve())
    assert b'version 4.16.0,' in run(l,'--version')
    os.environ['LEAN']=l
    return l
if __name__=='__main__':
    opt=sys.argv[1:]==['--lean']
    orig=Path('original')
    with TemporaryDirectory() as tmp:
        d=Path(tmp)
        for f in orig.glob('*.zip'):unpack(f,d)
        assert (d/'PT019-A03-to-A00-5E2.md').read_bytes()==Path('refs/PT019-A03-to-A00-5E2.md').read_bytes()
        sb=d/'PT019-SIGN-REQ-SWEEP-B.zip'
        assert sha256(sb.read_bytes()).hexdigest().startswith('34e952fb')
        unpack(sb,d)
        B,C=[d/('PT019-SIGN-REQ-SWEEP-'+s) for s in 'BC']
        assert (sums(B),sums(C))==(9,17)
        print('B 9/9 C 17/17')
        raw=[Path(f'lean/SweepCert{n}.lean').read_bytes() for n in (96,98,102)]
        assert all(y.rstrip().startswith(x.rstrip()) for x,y in zip(raw,raw[1:]))
        assert raw[1:]==[(src/'lean/SweepCert.lean').read_bytes() for src in (B,C)]
        l=lean() if opt else None
        for k in ('BENCH','FLIP','JUMP'):
            root='PT019-SWEEP-'+k+'-A00'; src=d/root
            r=(B if k=='BENCH' else C)/k.lower()
            assert (src/(root+'.md')).read_bytes()==(r/(root+'.md')).read_bytes()
            sums(src)
            if k!='BENCH':
                for name in ('axioms.txt',k.title()+'.lean'):
                    assert (src/'lean'/name).read_bytes()==(r/'lean-A00'/name).read_bytes()
            if not opt:
                run('sh','replay.sh',wd=src,ref='records/'+k+'.out')
                a=run(sys.executable,'-IB','hv.py',wd=r,ref=r/'hv.out')
                assert a==Path('records/'+k.lower()+'-hv.out').read_bytes()
                print(k,'Python x2 + A03')
            elif k!='BENCH':
                run('sh','replay-lean.sh',wd=src)
                print(k,'Lean')
        if not opt:
            for i in (1,2):
                run(sys.executable,'-IB','verify_bench.py',str(d/'PT019-SWEEP-BENCH-A00/check.py'),str(d),ref='records/bench-rank.out')
                for filename in ('pivots101.csv','tiers.csv'):
                    assert (d/filename).read_bytes()==(Path('records')/filename).read_bytes()
                run(sys.executable,'-IB','verify_5e2.py',ref='records/5e2.out')
            print('rank replay x2, 5E-2 replay x2')
        else:
            lines=Path('lean/prints.txt').read_text().splitlines()
            assert len(lines)==102
            for n,ref in [(98,'98'),(102,'102-1'),(102,'102-2')]:
                body=Path(f'lean/SweepCert{n}.lean').read_text()
                assert len(re.findall('^theorem ',body,flags=re.M))==n
                f=d/'Audited.lean'
                f.write_text(body+'\n'+'\n'.join(lines[:n])+'\n')
                res=run(l,str(f),ref='records/'+ref+'.out')
                assert b'sorryAx' not in res
                print(n, res.count(b'does not depend on any axioms'),'none',res.count(b'[propext]'),'propext')
            run(l,'lean/Change.lean',ref='records/change-lean.out')
            print('Change 7 local arithmetic checks')
        print('TEST OK')
