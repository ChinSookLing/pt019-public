"""Verify former packet manifests recursively, no execution of archived programs."""
from zipfile import ZipFile
from pathlib import Path
from io import BytesIO
from hashlib import sha256
def check(data,name,seen):
    digest=sha256(data).hexdigest()
    if digest in seen:return
    seen.add(digest)
    with ZipFile(BytesIO(data)) as f:
        assert f.testzip() is None and len(set(f.namelist()))==len(f.namelist())
        records=f.read('SHA256SUMS').decode().splitlines()
        keys=set()
        for a in records:
            h,path=a.split(maxsplit=1)
            path=path.lstrip('*')
            assert path not in keys
            keys.add(path)
            assert sha256(f.read(path)).hexdigest()==h,(name,path)
        assert set(f.namelist())==keys|{'SHA256SUMS'},(name,keys^set(f.namelist()))
        print(name,digest,len(keys))
        for path in f.namelist():
            if path.endswith('.zip'):check(f.read(path),path,seen)
if __name__=='__main__':
    seen=set()
    for p in sorted([*Path('history').glob('PT019*.zip'),*Path('.').glob('PT019*.zip')]):
        if p.name.startswith('PT019-M6-A00-SOLO-R9'):continue
        check(p.read_bytes(),p.name,seen)
    print("packets",len(seen))
