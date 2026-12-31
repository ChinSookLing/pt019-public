"""Offline replay, no writes to the submitted archive. Use sh replay.sh."""
import hashlib, os, re, shutil, subprocess, sys, tempfile, zipfile
from pathlib import Path
root=Path(__file__).resolve().parent
logs=root/"logs"
mode=sys.argv[1]
if mode not in ("quick","lean","full","mathlib") or not __debug__:
    raise SystemExit("Use sh replay.sh [quick|lean|full|mathlib], assertions enabled.")
def sha(f):
    return hashlib.sha256(f.read_bytes()).hexdigest()
def execute(args,cwd,env=None):
    r=subprocess.run(args,cwd=cwd,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    if r.returncode:
        print(r.stdout.decode(errors="replace"))
        r.check_returncode()
    return r.stdout
def extract(src,target):
    with zipfile.ZipFile(src) as z:
        assert all(not Path(f).is_absolute() and '..' not in Path(f).parts for f in z.namelist())
        z.extractall(target)
def manifest(dir):
    rows=(dir/"SHA256SUMS").read_text().splitlines()
    for row in rows:
        h,f=row.split("  ",1)
        assert sha(dir/f)==h,(dir,f)
    return len(rows)
def ax(data):
    if isinstance(data,Path):
        data=data.read_text()
    if isinstance(data,bytes):
        data=data.decode()
    return [s for s in data.splitlines() if s.startswith("'") and
        ("depends on axioms:" in s or "does not depend on any axioms" in s)]
def compile_group(wd,srcs,extra=''):
    wd.mkdir()
    env=dict(os.environ,LEAN_PATH=str(wd)+(':'+extra if extra else ''))
    results={}
    for src in srcs:
        shutil.copyfile(src,wd/src.name)
        res=execute(["lean","-s","65536","-o",src.stem+".olean",src.name],wd,env)
        for bad in (b'sorryAx',b'ofReduceBool',b'trustCompiler',b"declaration uses 'sorry'",b'error:'):
            assert bad not in res
        results[src.stem]=ax(res)
    return results

def check(tmp):
    archive=root/"input/PT019-SIGN-REQ-20261224-ALL.zip"
    assert sha(archive)=="64772175b23ad0b9d8642702e45d20982e39b84c6ba8807a8287bbe0794429b1"
    extract(archive,tmp)
    src=tmp/archive.stem
    assert manifest(src)==93
    f=src/"01-FAREY"
    for fzip in (root/"deps").glob("*.zip"):
        dest=f/"a00-fo/original"/fzip.name
        assert not dest.exists()
        shutil.copyfile(fzip,dest)
    assert sum(manifest(f/x) for x in ("sol","a00-sol","a00-fo","a00-frontback","a00-scales","a00-join"))==62
    k0=next((src/"02-K1").glob("*.zip"))
    r0=next((src/"03-R15-SRC").glob("*.zip"))
    for z in (k0,r0):
        extract(z,tmp)
    k=tmp/k0.stem
    r=tmp/r0.stem
    assert manifest(k)==4 and manifest(r)==17
    kb=tmp/"opus"
    extract(k/"PT019-K1-A02.zip",kb)
    assert manifest(kb)==18
    assert (src/"02-K1/A03-K1Arith-build.log").read_bytes()==(k/"A03-K1Arith-build.log").read_bytes()
    print("Outer 93/93. FAREY 62/62 with 3 supplements. K1 4/4, Opus 18/18, R15 17/17.")
    for row in (logs/"old_sources.sha256").read_text().splitlines():
        h,fn=row.split("  ",1)
        assert sha((r/fn[2:]) if fn.startswith('R/') else kb/fn)==h
    spec=kb/"lean/TFN_Spec_v02.lean"
    for path in (r/"lean", f/"a00-fo/lean",f/"a00-sol/lean"):
        assert sha(path/spec.name)==sha(spec)
    groups=[]
    for key,module,count in [('sol','Farey15',6),('fo','Farey7',5),
        ('frontback','Back',12),('scales','Scale',14),('join','Join',14)]:
        folder=f/('a00-'+key)
        exp=folder/('lean.expected' if key=='sol' else 'lean/expected.txt' if key=='fo' else 'lean/axioms.txt')
        groups.append((folder/"lean"/(module+".lean"),ax(exp),count))
    groups.extend([(kb/"lean/K1Bridge.lean",ax(kb/"ref/bridge-axioms.txt"),7),
                   (kb/"lean/K1Arith.lean",ax(k/"A03-K1Arith-build.log"),4),
                   (r/"lean/ShortRL.lean",ax(r/"A03-R15-axioms.log")[:4],4),
                   (r/"lean/ShortRL2.lean",ax(r/"A03-R15-axioms.log")[4:],7),
                   (src/"04-Sign127/Sign127.lean",ax(src/"04-Sign127/sign127.axioms"),4)])
    std={'propext','Quot.sound','Classical.choice'}
    table=["module\tname\tallowed_axioms_used\tevidence"]
    names=set()
    for file,expected,count in groups:
        decl=re.findall(r'^#print axioms (\w+)',file.read_text(),flags=re.M)
        assert len(decl)==len(expected)==count,file
        for name,line in zip(decl,expected):
            fullname=line.split("'")[1]
            assert fullname.split(".")[-1]==name and fullname not in names
            names.add(fullname)
            assert re.search(r'^theorem '+name+r'\b',file.read_text(),re.M),name
            deps=line.split('[')[1].rstrip(']').split(', ') if '[' in line else []
            assert set(deps)<=std
            source="A03_mathlib_log" if file.stem in ("K1Arith","ShortRL","ShortRL2") else "A00_rebuild"
            table.append("\t".join([file.stem,fullname,','.join(deps) or 'none',source]))
    assert len(names)==77
    assert ('\n'.join(table)+'\n')==(root/"theorems.tsv").read_text()
    print("77 distinct declarations, names and listed axiom sets matched.")
    for folder in (f/'sol',f/'a00-sol',f/'a00-fo',f/'a00-frontback',f/'a00-scales',f/'a00-join',kb):
        params=['sh','replay.sh']
        if folder==f/'a00-fo' and mode=='full':
            params.append('full')
        print("Running",folder.name,flush=True)
        execute(params,folder)
    out=execute([sys.executable,'-I','independent.py'],root)
    assert out==(logs/"independent.out").read_bytes()
    print(out.decode(),end="")
    if mode=='quick':
        print("No local Lean requested.")
        return
    ver=execute(["lean","--version"],tmp).decode()
    assert 'version 4.16.0,' in ver and '128a1e6b0a82' in ver,ver
    print(ver.strip())
    mods='TFN_Spec_v02 Endpoint Shift Block Core TightOwner TightCharge K1Bridge'.split()
    files=[kb/'lean'/(m+'.lean') for m in mods]
    files+=[g[0] for g in groups[:5]]+[root/'deps/DenseCheck.lean',groups[-1][0]]
    native=compile_group(tmp/'lean-core',files)
    for file,expected,count in groups:
        if file.stem in native:
            assert native[file.stem]==expected,file
    assert sum(count for file,_,count in groups if file.stem in native)==62
    print("Lean 4.16.0 core 62/62 locally rebuilt, axiom outputs matched.")
    assert ax(execute(["lean","NextChecks.lean"],root))==ax(logs/"next.axioms")
    print("Additional arithmetic 8/8, counted separately.")
    if mode=='mathlib':
        path=os.environ.get("PT019_MATHLIB_PATH","")
        if not path or not all(Path(p).is_absolute() and Path(p).is_dir() for p in path.split(':')):
            raise SystemExit("Set PT019_MATHLIB_PATH to the absolute LEAN_PATH of prebuilt Mathlib a6276f4c.")
        mods2="TFN_Spec_v02 GridAux Run2 ShortTrig ShortAvg ShortCoef ShortForb ShortRatio ShortTwo ShortGrid ShortRL ShortRL2".split()
        math=compile_group(tmp/'lean-k1',files[:8]+[kb/'lean/K1Arith.lean'],path)
        math.update(compile_group(tmp/'lean-r15',[r/'lean'/(m+'.lean') for m in mods2],path))
        for file,expected,count in groups[6:9]:
            assert math[file.stem]==expected,file
        print("Mathlib modules 15/15 locally rebuilt.")
    else:
        print("Mathlib 15 declarations checked against A03 transcripts only.")

with tempfile.TemporaryDirectory() as wd:
    check(Path(wd))
print("VERDICT REPLAY OK",mode)
