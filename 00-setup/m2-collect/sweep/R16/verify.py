#!/usr/bin/env python3
"""R16: deterministic offline audit; frozen bytes are read-only. Local k251 is a version-guard-only copy."""
import ast,csv,hashlib,io,math,sys,subprocess,tempfile,zipfile
from collections import Counter,defaultdict
from pathlib import Path
from fractions import Fraction as F
P=Path(__file__).resolve().parent; I=P/'inputs'; O=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else P/'result'
O.mkdir(parents=True,exist_ok=True)
H=lambda v:hashlib.sha256(v).hexdigest()
HF=lambda p:H(p.read_bytes())
def rows(p):
    with p.open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def table(n,header,rr):
    with (O/n).open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header);w.writerows(rr)
def unpack(z,d):
    with zipfile.ZipFile(z) as a:
        assert a.testzip() is None
        assert all((d/n).resolve().is_relative_to(d.resolve()) for n in a.namelist())
        a.extractall(d)
checks=[]
def manifest(root,m,tag):
    for l in m.read_text().splitlines():
        if not l.strip():continue
        h,n=l.split(maxsplit=1);n=n.lstrip('*');p=root/n;got=HF(p);assert h==got,(tag,n,h,got);checks.append((tag,n,h,got,'PASS'))
def coeff(v):return tuple(map(F,v.split(',')))
def minus(a,b):return tuple(x-y for x,y in zip(a,b))
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
assert HF(I/'PT019-R15-SUPPLY.zip')=='746c904a67bd8f054e0e381cc05c15af03f25d9f8caf04e6a3e53673dd8eb167'
assert HF(I/'PT019-M2-SWEEP-LIST.zip')=='99844875a0b46c231b28a26701472028070ad560f41d3ffc58b6c9ac033e4ba9'
with tempfile.TemporaryDirectory(prefix='pt019-r16-') as td:
    T=Path(td); S=T/'supply';unpack(I/'PT019-R15-SUPPLY.zip',S)
    manifest(S,S/'SHA256SUMS.txt','R15 supply outer; q253-255 hash only')
    Q=S/'q251';manifest(Q,Q/'SHA256SUMS','Q251 directory')
    Z=T/'q251zip';unpack(Q/'PT019-Q251.zip',Z);manifest(Z,Z/'SHA256SUMS','Q251 inner zip')
    for f in Z.rglob('*'):
        if f.is_file():assert f.read_bytes()==(Q/f.relative_to(Z)).read_bytes()
    manifest(S/'q252/a05',S/'q252/a05/SHA256SUMS','Q252 A05')
    L=T/'list';unpack(I/'PT019-M2-SWEEP-LIST.zip',L);L=L/'PT019-M2-SWEEP-LIST';manifest(L,L/'SHA256SUMS','frozen v2')
    frozen=(L/'PT019-M2-SWEEP-LIST.md').read_text(); lines=[l for l in frozen.splitlines() if any(l.startswith('| S%03d |'%i) for i in range(78,87))];assert len(lines)==9
    (O/'frozen_rows.txt').write_text('\n'.join(lines)+'\n')
    # No version impersonation. Explicit single-line guard adaptation, no other changes.
    old='assert sys.flags.optimize == 0 and sys.version_info[:3] == (3, 12, 16), sys.version'
    new='assert sys.flags.optimize == 0 and sys.version_info[:3] == (3, 13, 5), sys.version'
    original=(Q/'k251.py').read_text();assert original.count(old)==1 and (P/'k251_local.py').read_text()==original.replace(old,new)
    assert sys.version_info[:3]==(3,13,5) and sys.flags.optimize==0
    K=T/'k251';r=subprocess.run([sys.executable,'-I','-B',str(P/'k251_local.py'),str(I/'repo'),str(K)],capture_output=True,check=True);assert not r.stderr
    (O/'k251.stdout.txt').write_bytes(r.stdout)
    comparisons=[]
    for f in sorted(K.iterdir()):
        a=HF(f);b=HF(Q/'out'/f.name);assert a==b;(O/('k251-'+f.name)).write_bytes(f.read_bytes());comparisons.append((f.name,a,b,'MATCH'))
    assert len(comparisons)==6;table('k251_rebuild.tsv',['file','local_SHA','original_SHA','status'],comparisons)
    # Independent source/table check. Only the 9 r>=3 path layers are relation-kernel bindings.
    B=rows(K/'bind251.tsv');D=rows(K/'dpath251.tsv');assert len(B)==27 and len(D)==15
    assert Counter(x['row'].split('-')[0] for x in B)=={'C6':12,'C7':6,'S':5,'X':4}
    widths=[]
    for x in D:
        r0=int(x['r']);n=int(x['N']);d=int(x['d_path=cl2(r!*A^(r-1))']);
        if r0<3:continue
        ell=(r0-1).bit_length(); e=3*d+3*ell+1; raw=4*(d+ell)+3; cr={3:1,4:3,5:5}[r0];dim=x['dim_L']
        grp=[a for a in B if a['N']==str(n) and a['dim_L']==dim and a['current_rank_r']==str(r0)]
        assert len(grp)==(4 if n==6 else 1)
        for a in grp:
            assert a['L424_or_kernel_arg_s_x']==f'b+{d}' and a['kernel_basis_entry_s_E']==f'3b+{e}' and a['transient_IE_raw_product']==f'4b+{raw}'
            if a['site']!='D1':assert a['reduced_basis_s_R']==f'b+{d+cr}'
        widths.append((n,dim,r0,d,e,d+cr,raw,len(grp),'conditional'))
    assert len(widths)==9 and max(x[4] for x in widths if x[0]==6)==559 and max(x[4] for x in widths if x[0]==7)==2299
    table('entry_widths.tsv',['N','dim','rank','sx_offset','sE_offset','sR_offset_nonD1','IE_raw_offset','binding_rows','scope'],widths)
    # Correct textual row references, not the frozen table. Verify exact scope from row keys.
    g1=[a['row'] for a in B if a['row'].startswith(('C6-','C7-')) and int(a['current_rank_r'])>=4 and a['site'] in ('R2','B5','B7')]
    d1=[a['row'] for a in B if a['site']=='D1'];assert g1==['C6-1','C6-2','C6-3','C7-13','C7-14','C7-16'] and d1==['C6-4','C6-8','C6-12']
    table('Q251_text_errata.tsv',['scope','old_text','actual_table','effect'],[['G1 CL6','C6-5/6/7','C6-1/2/3','row reference only; r4 still GAP'],['G1 CL7','C7-14/15/17','C7-13/14/16','row reference only; r4/r5 still GAP'],['G4 D1','4 rows','C6-4/8/12 (3 rows)','no Q246 replay; GAP remains']])
    # Q246 source-level local kernel replay: only exact int_kernel function extracted via AST; no other application code.
    repo=I/'repo/02-m2/q029';m=repo/'srczip/Q058/A/q058/m2_first.py';assert HF(m)=='ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39'
    nd=next(x for x in ast.parse(m.read_text()).body if isinstance(x,ast.FunctionDef) and x.name=='int_kernel');ns={};exec(compile(ast.Module(body=[nd],type_ignores=[]),str(m),'exec'),ns)
    ik=ns['int_kernel'];rr=[]
    for job in ['chain6','chain6b','chain6s','zr7','zr8']:
        p1=repo/f'q246/runs/h1/{job}.tsv';p2=repo/f'q246/runs/h2/{job}.tsv';assert p1.read_bytes()==p2.read_bytes(); count=0; maxsx=0;maxsE=0
        for a in rows(p1):
            x=list(map(int,a['x'].split(',')));r0=int(a['r']);assert len(x)==r0 and math.gcd(*x)==int(a['g'])
            sx=max(abs(z).bit_length() for z in x);assert sx==int(a['sx']);assert sum(z*z for z in x).bit_length()==int(a['n2bits'])
            E=ik([x],r0);assert len(E)==r0-1 and all(sum(t*y for t,y in zip(x,e))==0 for e in E)
            sE=max(abs(z).bit_length() for e in E for z in e);assert sE==int(a['sE']);count+=1;maxsx=max(maxsx,sx);maxsE=max(maxsE,sE)
        rr.append((job,count,maxsx,maxsE,'PASS; local int_kernel only'))
    assert sum(a[1] for a in rr)==12322
    table('Q246_kernel_replay.tsv',['job','records','max_sx','max_sE','status'],rr)
    assert not rows(K/'xmax251.tsv')
    # Q215 historical 3.12.16 receipts, not local 3.12 execution. Cross compare previous continuation.
    A=Q/'q215audit';assert (A/'q215_run1.txt').read_bytes()==(A/'q215_run2.txt').read_bytes();assert (A/'q215_hash_run1.txt').read_bytes()==(A/'q215_hash_run2.txt').read_bytes()
    manifest(A,A/'q215_hash_run1.txt','Q215 receipt h1');manifest(A,A/'q215_hash_run2.txt','Q215 receipt h2')
    ac=[]
    for l in (A/'q215_hash_run1.txt').read_text().splitlines():
        h,n=l.split();got=HF(I/'q215'/n);assert got==h==HF(A/n);ac.append((n,h,got,'MATCH'))
    assert len(ac)==5;table('Q215_cross_version.tsv',['file','3.12.16_receipt_SHA','3.13.5_prior_SHA','status'],ac)
    ds=rows(A/'stderr_compare.tsv');sh=rows(A/'shadow_counts.tsv');core=rows(A/'cmp211_core_compare.tsv');assert len(ds)==36 and all(a['status']=='MATCH' and a['local_normalized_SHA256']==a['Hesper_normalized_SHA256'] for a in ds);assert len(sh)==40 and all(all(int(a[k])==0 for k in ('construct_frozen_fail','construct_frozen_differs','umn_r7_float_misorder')) for a in sh);assert len(core)==4 and all(a['status']=='MATCH' and a['local_core_SHA256']==a['reference_core_SHA256'] for a in core)
    table('Q215_audit_counts.tsv',['test','records','violations','evidence'],[('stderr',36,0,'historical normalized SHA'),('shadow',40,0,'historical banners'),('core',4,0,'historical core hashes')])
    # Q252 item 1-4 independent exact arithmetic, anchored against R15 frozen receipt.
    expected=dict((n.removeprefix('./result/q248-'),h) for l in (I/'R15-SHA256SUMS').read_text().splitlines() if './result/q248-' in l for h,n in [l.split(maxsplit=1)])
    U=I/'q248'
    for f in U.glob('*.tsv'):assert HF(f)==expected[f.name]
    co=rows(U/'B_d_coefficients.tsv');led=rows(U/'B_component_ledger.tsv');tail=rows(U/'common_tail_events.tsv');zr=rows(U/'early_ZR_routes.tsv')
    assert len(co)==5 and len(led)==119 and len(tail)==20 and len(zr)==6
    delta_list=[695022820452,365814786012,307227121320,2117928,947560012];deltas=[];sums=defaultdict(lambda:(F(0),)*5)
    assert sum(a['owner']=='L_d not B_d' for a in led)==5
    for a in led:
        if a['owner']=='L_d not B_d':
            assert a['delta']=='NA' and a['new_coeff']=='outside B_d';continue
        d=coeff(a['delta']);assert d==minus(coeff(a['new_coeff']),coeff(a['old_coeff']));sums[int(a['dim'])]=plus(sums[int(a['dim'])],d)
        assert a['owner']=='B_d';assert 'D1' not in a['component'] and 'D2' not in a['component']
    for a,num in zip(co,delta_list):
        d=int(a['dim']);c=minus(coeff(a['new_B_ls312']),coeff(a['old_B']));assert c==coeff(a['delta_vs_CP04'])==sums[d]==(F(num),0,0,0,0);deltas.append((d,*c,'PASS'))
    table('Q252_delta.tsv',['dim','c0','c1','c2','c3','c4','status'],deltas)
    # Site 410 is one new charge in dim5, not an additional repeated greedy rank.
    hits=[a for a in led if a['CP04_file_line']=='NEW'];assert len(hits)==1,(hits,)
    phi=32*50**3+116*50**2+148*50+64;cost=220*phi+4;assert phi==4297464 and cost==945442084 and int(hits[0]['dim'])==5 and coeff(hits[0]['delta'])==(F(cost),0,0,0,0)
    table('Q252_site410.tsv',['dim','beta','Phi_V2','charge','new_rows'],[(5,50,phi,cost,len(hits))])
    tt=[]
    for d in range(1,6):
        t=[a for a in tail if int(a['dim'])==d];assert len(t)==4 and {a['event'] for a in t}=={'C01','C02','C04','C05'}
        for a in t:
            cnt=int(a['calls']);assert cnt==(0 if d>=4 and a['event']=='C02' else 1) and a['owner']=='T_d';assert a['event'] not in ('D1','D2')
            if a['event']=='C05':assert a['actual_source']=='dispatch7:28,56-57'
        tt.append((d,sum(int(a['calls']) for a in t),*tuple(sum(coeff(a['coeff_c0_c4'])[i] for a in t) for i in range(5))))
    table('Q252_tail.tsv',['dim','calls','c0','c1','c2','c3','c4'],tt)
    zz=[]
    for a in zr:
        pre=coeff(a['new_actual_prefix_with_reserves']);tailc=coeff(a['actual_ZR_tail_candidate']);total=coeff(a['early_total']);assert plus(pre,tailc)==total
        assert minus(coeff(a['new_prefix_including_reserves']),plus(coeff(a['removed_hit_C3']),coeff(a['removed_hit_4_closed_slots'])))==pre
        assert minus(coeff(a['removed_hit_4_closed_slots']),tailc)==coeff(a['old_closed_reserve_minus_tail'])
        zz.append((a['dim'],a['hit_rank'],','.join(map(str,tailc)),'5/5 coefficients match'))
    table('Q252_ZR.tsv',['dim','rank','tail','status'],zz)
    wa=rows(U/'angle_widths.tsv');ww=[]
    for a in wa:
        if int(a['rank'])<3:continue
        b=int(a['A_bits']);s=int(a['key_stored_bits']);c=int(a['key_compare_product_bits']);op=int(a['uniform_F_operand_bits']);assert s==2*b+1 and c==4*b+3 and op==2*b+3;ww.append((a['dim'],a['rank'],b,s,c,op,'arithmetic matches; proof of uniform operand reserve OPEN'))
    assert len(ww)==6 and len(rows(U/'Delta7_register.tsv'))==48
    table('Q252_widths_OPEN.tsv',['dim','rank','a','stored','cross','operand','scope'],ww)
    table('manifest_checks.tsv',['scope','member','expected','actual','status'],checks)
    table('manifest_counts.tsv',['scope','count'],sorted(Counter(x[0] for x in checks).items()))
    print('R16 manifests',len(checks),'PASS; k251 6/6; 12322 local kernel records; Q215 5/5 cross version; Q252 items 1-4 TEST, 5 OPEN')
