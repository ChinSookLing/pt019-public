#!/usr/bin/env python3
"""R15 independent offline audit. Frozen archives are read-only; replay only in temp copies."""
from pathlib import Path
from fractions import Fraction as F
import ast,csv,hashlib,io,json,math,re,shutil,subprocess,sys,tempfile,zipfile
P=Path(__file__).resolve().parent
O=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else P/'result'
O.mkdir(parents=True,exist_ok=True)
H=lambda b:hashlib.sha256(b).hexdigest()
HF=lambda p:H(p.read_bytes())
def rows(p):
    with p.open(newline='',encoding='utf-8') as f:return list(csv.DictReader(f,delimiter='\t'))
def tab(name,header,rr):
    with (O/name).open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header);w.writerows(rr)
def unpack(z,d):
    d.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(z) as a:
        assert a.testzip() is None
        assert all((d/n).resolve().is_relative_to(d.resolve()) for n in a.namelist())
        a.extractall(d)
def checkmanifest(base,mf,label):
    global manifests
    count=0
    for line in mf.read_text().splitlines():
        if not line.strip():continue
        h,n=line.split(maxsplit=1);n=n.lstrip('*');p=base/n
        assert p.is_file(),(label,n)
        actual=HF(p);assert actual==h,(label,n,h,actual)
        manifests.append((label,n,h,actual,'PASS'));count+=1
    return count
def run(script,*args):
    a=subprocess.run([sys.executable,'-I','-S','-B',str(script),*map(str,args)],cwd=script.parent,capture_output=True,check=True)
    assert not a.stderr,a.stderr
    return a.stdout
assert HF(P/'inputs/PT019-R14-SUPPLY.zip')=='e76a21b0dbdbf6abea924425de4ebcec96e3217d983859544277f8b100ce2443'
assert HF(P/'inputs/PT019-M2-SWEEP-LIST.zip')=='99844875a0b46c231b28a26701472028070ad560f41d3ffc58b6c9ac033e4ba9'
with tempfile.TemporaryDirectory(prefix='pt019-r15-') as t:
    T=Path(t); S=T/'supply'; unpack(P/'inputs/PT019-R14-SUPPLY.zip',S)
    manifests=[]; mc=[]
    mc.append(('supply outer',checkmanifest(S,S/'SHA256SUMS.txt','supply outer')))
    for rel in ['q215','q245/a02','q246','q166/gptc-cp04']:
        a=S/rel; mc.append((rel,checkmanifest(a,a/'SHA256SUMS',rel)))
    zips={
        'Q250':S/'q250/PT019-Q250.zip',
        'Q247':S/'q247/PT019-Q247.zip',
        'Q245-input':S/'q245/PT019-Q245.zip',
        'Q245-A02':S/'q245/a02/PT019-Q245-A02.zip',
        'Q246':S/'q246/PT019-Q246.zip',
        'Q215-FINAL':S/'q199/gptc-q215-final/PT019-Q215-GPT-C-G6-R1-FINAL.zip',
        'Q215-PARTIAL':S/'q215/gptc-r1-partial/PT019-Q215-GPT-C-G6-R1-PARTIAL.zip',
        'Q248':S/'q199/gptc-q248/PT019-Q248-GPTC.zip',
        'Q166-CP04':S/'q166/gptc-cp04/PT019-Q166-GPT-C-CP04.zip'}
    roots={}
    for label,z in zips.items():
        d=T/label;unpack(z,d)
        mf=list(d.glob('SHA256SUMS'))+list(d.glob('*/SHA256SUMS'))
        assert len(mf)==1,(label,mf)
        root=mf[0].parent;roots[label]=root
        mc.append((label,checkmanifest(root,mf[0],label)))
    q248=roots['Q248'];orig=T/'Q248-original';unpack(q248/'inputs/PT019-Q248-original.zip',orig)
    mc.append(('Q248 original',checkmanifest(orig,orig/'SHA256SUMS','Q248 original')))
    # Cross-check separately exported manifest copies against their actual archive payloads.
    for rel,d in [('q248',orig),('q250',roots['Q250'])]:
        assert (S/rel/'SHA256SUMS').read_bytes()==(d/'SHA256SUMS').read_bytes()
        mc.append((rel+' external copy',checkmanifest(d,S/rel/'SHA256SUMS',rel+' external copy')))
    assert HF(roots['Q166-CP04']/'recalc.py')=='aa2dc9a90b73f0b3e322c0e04f67a47e06c7e25c4b040bc19631b226cebbe45a'
    assert HF(orig/'inputs/umn_v2.py')=='60cd0040e8d1a97d8aa75a18e0341fa818f6c3f9b90189d20591649c5abc7824'
    assert HF(orig/'inputs/g2cl7_v4.py')=='e87706427e75f15974c24b83238ec016488927589e601eea8526751cf5eceebb'
    tab('manifest_checks.tsv',['manifest','member','expected','actual','status'],manifests)
    tab('manifest_counts.tsv',['manifest','checks'],mc)
    # S072, source ledger versus mapped actual common-tail event.
    assert HF(q248/'inputs/q177_closure_ledger.tsv')=='29e4f5aebd55e54ab2ead57186c52b740138835d3da1835ed85eba7d66c16d64'
    old=rows(q248/'inputs/q177_closure_ledger.tsv');tail=rows(q248/'result/common_tail_events.tsv')
    c05=[]
    poly=lambda s:tuple(map(F,s.split(',')))
    plus=lambda a,b:tuple(x+y for x,y in zip(a,b))
    for d in range(1,6):
        a=[r for r in old if int(r['dim_L'])==d and r['cost']=='C_min'];b=[r for r in tail if int(r['dim'])==d and r['event']=='C05']
        assert len(a)==len(b)==1 and a[0]['calls']==b[0]['calls']=='1' and b[0]['owner']=='T_d'
        assert poly(b[0]['coeff_c0_c4'])==(650,310,36,0,0)
        c05.append((d,a[0]['source'],b[0]['actual_source'],1,b[0]['coeff_c0_c4'],'TEST; same model and width'))
    tab('c05_five.tsv',['dim','old_source','new_source','calls','coefficients','scope'],c05)
    # S073: independently inspect historical Q246 records, no new solver invocation.
    q246=S/'q246'; groups={}; evidence=[]
    for k in ('h1','h2'):
        out=run(q246/'sum246.py',q246/'runs'/k);assert out==(q246/'runs'/k/'sum246.txt').read_bytes();(O/f'q246-{k}.out').write_bytes(out)
        for job in ('chain6','chain6b','chain6s','edge','zr7','zr8'):
            rr=rows(q246/'runs'/k/(job+'.tsv'));prev=None
            for r in rr:
                x=tuple(map(int,r['x'].split(','))); sx=max(abs(v).bit_length() for v in x)
                assert math.gcd(*x)==int(r['g'])==1 and sx==int(r['sx'])
                assert sum(v*v for v in x).bit_length()==int(r['n2bits'])
                if r['site']=='R2':prev=r
                else:assert prev and all(prev[c]==r[c] for c in ('x','sE','sR'))
                if job=='chain6b' and r['site']=='B5-chain' and r['r']=='4' and int(r['sE'])>12:
                    assert int(r['sE'])==13;evidence.append((k,job,r['site'],r['r'],r['x'],r['sx'],r['sE']))
                key=(k,'stress' if job.startswith('zr') else 'chain',r['site'],r['r']);g=groups.setdefault(key,[0,0,0]);g[0]+=1;g[1]=max(g[1],sx);g[2]=max(g[2],int(r['sE']))
        assert sum(g[0] for key,g in groups.items() if key[0]==k)==12322
    assert len(evidence)==6
    tab('q246_entry_exceptions.tsv',['run','job','site','rank','x','sx','sE'],evidence)
    tab('q246_entry_groups.tsv',['run','domain','site','rank','count','max_sx','max_sE'],[(*k,*v) for k,v in sorted(groups.items())])
    # Q245 exact parameter and cost sums. S073/S074.
    q245=roots['Q250'];out=run(q245/'k245.py');assert H(out)=='0de8e49299bdc619516c67b9f08fce8eefaf4f80c4b2e894d485c3b83faa7209';assert out==(q245/'k245.out').read_bytes();(O/'k245.out').write_bytes(out)
    ceil=lambda q:-(-q.numerator//q.denominator)
    s=13;n=4;m=3;R0=2*s+2;env=[R0*j for j in range(1,m+1)];sw=ceil(F(241,100)*sum(env[:2]));sx=ceil(F(env[-1],2));ell=sx+2;raw=((2**(2*ell+1)*3**ell)-1).bit_length()
    vals=(R0,*env,sw,5*sw+5,5*sw+9,sx,ell,3*ell+1,raw,2*sx+3)
    assert vals==(28,28,56,84,203,1020,1024,42,44,133,159,87)
    tab('m3_parameters.tsv',['R0','env1','env2','env3','sw','G_lll34','G_B5','sx','ell','wU','raw','rounds'],[vals])
    expected={('C2',3):(97428078151,95988843391),('C2',2):(618309639,556488235),('V2',3):(10451057010961,10133494611991),('V2',2):(40681951355,36837511835)}
    prices=[]; model=None; mm=None; parts=None
    for line in out.decode().splitlines():
        if line.startswith('== B  model '):model=line.split()[3].rstrip(':')
        if line.startswith('  m='):
            mm=int(line[4]);mm=mm if '[main,' in line else None;parts=None
        if mm and line.startswith('    per gso '):
            m0=re.search(r'per gso (\d+) \| B5 parts: gso (\d+), signed_conditions own (\d+), rel_valid own (\d+), lll34 own (\d+), int_kernel (\d+)',line);assert m0;parts=tuple(map(int,m0.groups()))
        if mm and line.startswith('    per fail_check'):
            b5,b7=map(int,re.findall(r'<= (\d+)',line));per,g,sg,rv,ll,ik=parts;assert sum(parts[1:])==b5
            gl=1020 if mm==3 else 40;assert per*gl+ll+ik==b7 and g==per*(gl+4)
            assert (b5,b7)==expected[model,mm];prices.append((model,mm,13,per,g,sg,rv,ll,ik,b5,b7,'TEST/conditional'))
    assert len(prices)==4
    tab('price_checks.tsv',['model','m','s','gso_unit','gso_total','signed_own','rel_valid_own','lll34_own','int_kernel','B5','B7','scope'],prices)
    # S075. Rebuild in a disposable copy, then verify every saved certificate row.
    q215=roots['Q215-FINAL'];q215copy=T/'q215audit';shutil.copytree(q215,q215copy)
    (O/'q215-audit.out').write_bytes(run(q215copy/'audit_final.py')+run(q215copy/'audit_domains.py'))
    changes=[]
    for p in q215copy.rglob('*'):
        if p.is_file():
            rel=p.relative_to(q215copy);origp=q215/rel
            if not origp.exists() or HF(p)!=HF(origp):changes.append(str(rel))
    assert not changes,changes
    summary=json.loads((q215copy/'continuation/audit_summary.json').read_text());assert summary['mode_match']==22 and summary['R1_same']==475 and summary['R1_regenerated']==8 and summary['R1_unexpected_changes']==0
    cert=[]
    for name in ('result/reg_certificates.tsv','continuation/text_certificates.tsv'):
        for i,r in enumerate(rows(q215/name),1):
            u=ast.literal_eval(r['u']);a,D=int(r['a']),int(r['D']);slack=min(7*min(a*v%D,D-a*v%D)-D for v in u)
            assert 0<a<D and slack>=0 and slack==int(r['min_slack']);assert r.get('route')!='ZR output' or slack>0
            cert.append((name,i,slack,'PASS'))
    assert len(cert)==4286
    tab('q215_cert_checks.tsv',['table','row','slack','status'],cert)
    dom=rows(q215/'continuation/r7_domain_checks.tsv');assert len(dom)==3938 and all(r['status']=='TEST' for r in dom)
    resources=rows(q215/'continuation/all_table_receipts.tsv');assert len(resources)==12 and all('exhausted' in r['result'] for r in resources)
    tab('q215_summary.tsv',['item','count'],[('reg cert',4154),('text cert',132),('R7 domain subset',3938),('old unchanged',475),('derived regenerated',8),('mode match',22),('historical exhausted',12)])
    # S077: original generator(s) replay, exact coefficientwise subtraction and event accounting.
    q248out=T/'q248out';(O/'q248-replay.out').write_bytes(run(q248/'recalc.py',q248out))
    compare=[]
    for p in sorted(q248out.iterdir()):
        if not p.is_file():continue
        original=q248/'result'/p.name;assert original.exists()
        ok=HF(p)==HF(original)
        # The only admitted different lines are interpreter version lines for other CPython versions.
        assert ok,(p.name,'nonidentical');compare.append((p.name,HF(original),HF(p),'MATCH'))
        shutil.copyfile(p,O/('q248-'+p.name))
    assert len(compare)==22
    tab('q248_rebuild.tsv',['name','historical','replay','status'],compare)
    delta=[695022820452,365814786012,307227121320,2117928,947560012]
    btab=[]
    for r in rows(q248out/'B_d_coefficients.tsv'):
        d=int(r['dim']);diff=tuple(a-b for a,b in zip(poly(r['new_B_ls312']),poly(r['old_B'])));assert diff==poly(r['delta_vs_CP04'])==(delta[d-1],0,0,0,0)
        tot=(F(0),)*5
        for ev in tail:
            if int(ev['dim'])==d:tot=plus(tot,poly(ev['coeff_c0_c4']))
        assert tot==poly(r['T_d'])==((2876,1360,162,0,0) if d<=3 else (2134,1010,120,0,0))
        btab.append((d,*map(str,diff),r['T_d'],'TEST; ls312 model conditional'))
    assert len(btab)==5
    tab('B_d_independent_delta.tsv',['dim','c0','c1','c2','c3','c4','T_d','scope'],btab)
    early=rows(q248out/'early_ZR_routes.tsv');assert len(early)==6
    for r in early:
        assert all(x>=0 for x in poly(r['old_closed_reserve_minus_tail']))
    assert len(rows(q248out/'Delta7_register.tsv'))==48 and len(rows(q248out/'key_probes.tsv'))==528
    print('manifest records',len(manifests),'C05',len(c05),'Q246 two runs',sum(g[0] for g in groups.values()),'Q245 rows',len(prices),'Q215 cert',len(cert),'Q215 domain',len(dom),'Q248 files',len(compare),'Delta7',48)
