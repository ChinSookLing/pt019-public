"""S003 only. Standard library; no executing frozen research code. Verify archived evidence, not a new solver run."""
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
from hashlib import sha256
import ast, csv, json, re, posixpath, sys, math, itertools, collections
R=Path(__file__).resolve().parent
D=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else R/'inputs'
O=R/'result'; O.mkdir(exist_ok=True)
H=lambda b:sha256(b).hexdigest()
def table(n,head,rows):
    with (O/n).open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow(head);w.writerows(rows)
def rd(z,n):return z.read(n)
def dic(b):return list(csv.DictReader(b.decode().splitlines(),delimiter='\t'))
def member(z,suffix):
    ns=[n for n in z.namelist() if n.endswith(suffix) and not n.endswith('/')];assert len(ns)==1,(suffix,ns);return ns[0]
inputs={}
for l in (R/'INPUT_SHA256SUMS').read_text().splitlines():
    h,n=l.split(maxsplit=1);p=D/n;assert H(p.read_bytes())==h,n
    inputs[n]=ZipFile(p);assert inputs[n].testzip() is None,n
v=inputs['PT019-M2-SWEEP-LIST.zip']; source=inputs['PT019-Q215-GPTC-G6.zip'];final=inputs['PT019-Q215-GPT-C-G6-R1-FINAL.zip']; q248=inputs['PT019-Q248 2.zip'];sup=inputs['PT019-GPTC-MC-SUPPLY.zip'];s1=inputs['PT019-Q236-S1-FINAL.zip'];prev=inputs['PT019-M2-SWEEP-R01.zip']
checks=[];counts=[]
for n,z in inputs.items():
    c=0
    for m in sorted(z.namelist()):
        if m.split('/')[-1]!='SHA256SUMS':continue
        for l in rd(z,m).decode().splitlines():
            if not l.strip():continue
            h,p=l.split(maxsplit=1);p=posixpath.normpath(posixpath.join(posixpath.dirname(m),p.lstrip('* ')))
            actual=H(rd(z,p));assert actual==h,(n,p);checks.append([n,m,p,h,actual,'MATCH']);c+=1
    counts.append([n,c,'MATCH'])
assert len(checks)==1354
# Full manifest audit reproducible; compact counts, do not duplicate each manifest entry in new artifact.
table('input_verification.tsv',['archive','manifest_entries','result'],counts)
listing=rd(v,member(v,'/PT019-M2-SWEEP-LIST.md')).decode();rows=re.findall(r'^\| (S\d{3}) \| ([^|]+?) \| ([^|]+?) \| ([^|]+?) \|',listing,re.M)
assert len(rows)==88 and [r[0] for r in rows]==[f'S{i:03d}' for i in range(1,89)]
assert 'T8\uff08cl7chain_v4\uff09\u3001K1\u2013K4 \u7ef4\u6301' in listing
assert rows[2][2]=='cl7chain_v4 \u00b7 Q132 TEST'
assert 'S001 K; S002 T' in rd(prev,'CHECKPOINT.md').decode()
base='02-m2/q029/q132/'; lp=base+'logs/'
# Independent cross-pins: frozen source, actual loader's pinned SHA, Q248 original nested archive.
loader=rd(source,'02-m2/q029/q211/swap211.py').decode()
pins=dict(re.findall(r"V4DIR \+ '/([^']+)'\s*:\s*'([0-9a-f]{64})'",loader));assert len(pins)==7
other=ZipFile(BytesIO(rd(q248,'inputs/cl7chain_v4.zip')));assert other.testzip() is None
pinrows=[]
for name,h in sorted(pins.items()):
    p=base+'cl7chain_v4/'+name;b=rd(source,p);c=rd(other,'cl7chain_v4/'+name);assert H(b)==h and b==c
    pinrows.append([name,p,h,H(b),H(c),'MATCH'])
table('q132_source_pins.tsv',['module','source_member','loader_expected','q215_source_sha','q248_source_sha','status'],pinrows)
# Run receipts and direct re-comparison of original Q132 against two Q215 v5 TEST runs.
jobs=['replay45','replay46','edge','w6','chain46','chain45','stress','dir4','dir5']
rcs={}
for n in ['rc.txt','rc_b.txt']:
    for j,c,w in re.findall(r'^(\w+) rc=(\d+) wall=(\d+)s',rd(source,lp+n).decode(),re.M):rcs[j]=(int(c),int(w))
assert set(rcs)==set(jobs) and all(c==0 for c,w in rcs.values())
assert 'dir4b, dir5b not run' in rd(source,lp+'rc_b.txt').decode()
receipts={(x['name'],x['run']):x for x in map(json.loads,rd(final,'result/jobs.jsonl').decode().splitlines()) if x['group']=='reg' and x['name'] in jobs};assert len(receipts)==18
prior={(x['job'],int(x['run']),x['artifact_or_normalization']):x for x in dic(rd(final,'result/baseline_compare.tsv')) if x['group']=='reg' and x['job'] in jobs}
def norm(j,e,b):
    s=b.decode()
    if e=='.tsv':
        lines=[l.split('\t') for l in s.split('\n')];i=lines[0].index('s');return '\n'.join('\t'.join(c[:i]+c[i+1:]) if len(c)>i else '\t'.join(c) for c in lines).encode()
    if e=='.fam.tsv':return '\n'.join('\t'.join(l.split('\t')[:3]) for l in s.split('\n')).encode()
    if e=='.stats':
        d=json.loads(s)
        for k in ('wall_s','prep_s_total','prep_s_max'):d.pop(k,None)
        return json.dumps(d,indent=1,sort_keys=True).encode()
    if e=='.log' and j.startswith(('replay','dir')):return '\n'.join(l.rsplit(' ',1)[0] for l in s.split('\n')).encode()
    return b
comp=[];receiptrows=[]
for j in jobs:
    for run in (1,2):
        rr=receipts[j,run];assert rr['state']=='COMPLETE' and rr['rc']==0
        assert H(rd(final,rr['out']))==rr['sha']
        pre=f'result/reg/run{run}/{j}'
        for e in ['.out','.log','.tsv','.stats','.fam.tsv','.r7.tsv']:
            if lp+j+e not in source.namelist() and pre+e not in final.namelist():
                assert (j,run,e) not in prior;continue
            b=rd(source,lp+j+e);a=rd(final,pre+e);x,y=norm(j,e,a),norm(j,e,b)
            assert x==y,(j,run,e)
            pr=prior[j,run,e];assert pr['actual_sha256']==H(x) and pr['ref_sha256']==H(y) and pr['first_difference']=='MATCH'
            comp.append([j,run,e,H(a),H(b),H(x),H(y),'MATCH'])
        receiptrows.append([j,rcs[j][0],rcs[j][1],run,rr['rc'],rr['gnu_time'],rr['sha'],'MATCH'])
assert len(comp)==104
table('q132_v5_comparison.tsv',['job','run','artifact','local_raw_SHA','original_raw_SHA','local_normalized_SHA','original_normalized_SHA','status'],comp)
table('execution_receipts.tsv',['job','Q132_rc','Q132_wall_s','Q215_run','Q215_rc','Q215_GNUtime_wall_RSS_KiB_rc','Q215_stdout_SHA','status'],receiptrows)
# Verify original and both v5 archives directly with integer remainder, rank-2 minors, domain and threshold.
# Counts are serialized records, not disjoint inputs. No claim of certifying unlogged LR2-SQ endpoints.
certs=[];seen=set();summary=[];dim=collections.Counter()
for label,z,pfx in [('Q132-original',source,lp),('Q215-v5-run1',final,'result/reg/run1/'),('Q215-v5-run2',final,'result/reg/run2/')]:
    for j in jobs:
        st=json.loads(rd(z,pfx+j+'.stats'));assert not st.get('exc')
        n={'dispatch':0,'r7':0};eq={'dispatch':0,'r7':0};th_eq=0
        for e,kind in [('.tsv','dispatch'),('.r7.tsv','r7')]:
            for i,r in enumerate(dic(rd(z,pfx+j+e)),1):
                assert r.get('a') and r.get('D') and r.get('u'),(label,j,i)
                u=tuple(ast.literal_eval(r['u']));a,d=int(r['a']),int(r['D']);assert 0<a<d and len(u)==6 and all(v>0 for v in u) and list(u)==sorted(set(u))
                remainders=[(a*v)%d for v in u];slack=min(min(7*t-d,6*d-7*t) for t in remainders);assert slack>=0,(label,j,i)
                n[kind]+=1;eq[kind]+=slack==0;seen.add((u,a,d))
                if kind=='dispatch':
                    assert r['status']=='ok' and r['closed']=='True' and (r['eq']=='True')==(slack==0) and math.gcd(*u)==1
                    if label=='Q132-original':dim[int(r['dim'])]+=1
                    if j=='dir5':assert r['dim']=='5' and int(r['reduce12'])==1
                else:
                    A=ast.literal_eval(r['A']);x=ast.literal_eval(r['x']);assert len(A)==6 and len(x)==2 and all(len(w)==2 and any(w) for w in A)
                    assert math.gcd(*x)==1 and tuple(sum(t*s for t,s in zip(w,x)) for w in A)==u
                    assert any(w[0]*v[1]!=w[1]*v[0] for w,v in itertools.combinations(A,2))
                    L=max(sum(map(abs,w)) for w in A);delta=sum(map(abs,x))-21*L;assert delta<=0;th_eq+=delta==0
        assert n['r7']==st['r7_rows']==st['calls'].get('r7.closed',0) and eq['r7']==st['calls'].get('r7.eq',0)
        assert n['dispatch']==st['closed'] and eq['dispatch']==st['eq']
        summary.append([label,j,n['dispatch'],eq['dispatch'],n['r7'],eq['r7'],th_eq,'MATCH'])
        certs.append([label,j,n['dispatch']+n['r7']])
assert sum(x[2] for x in certs)==6231
assert set(dim)==set(range(1,6)) and sum(dim.values())==108
edge=next(x for x in summary if x[:2]==['Q132-original','edge']);assert edge[4:7]==[1852,616,664]
assert json.loads(rd(source,lp+'edge.stats'))['calls']['certify.route.LR2-SQ']==1321
table('certificate_recheck.tsv',['configuration','job','dispatch_records','dispatch_equal','r7_records','r7_equal','rank2_threshold_equal','status'],summary)
table('dispatch_dimensions.tsv',['dim','Q132_serialized_dispatch_records'],sorted(dim.items()))
# Original family comparison receipts; check equal hashes, keep skipped/timeouts as not compared.
cmps=dic(rd(source,lp+'cmp132.tsv'));match=[r for r in cmps if r['equal']=='True'];skips=[r for r in cmps if r['equal']=='-'];assert len(cmps)==35 and len(match)==27 and len(skips)==8 and all(r['v2_sha']==r['v3_sha'] for r in match)
table('original_family_comparison.tsv',['chain','S','v2_s','v2_sha','v3_sha','status'],[[r['chain'],r['S'],r['v2_s'],r['v2_sha'],r['v3_sha'],'MATCH' if r['equal']=='True' else 'NOT_COMPARED'] for r in cmps])
# Later receipts are segregated, not a transfer of Q217 proof to v4.
q217=rd(sup,member(sup,'/PT019-Q217-A00-ORIGINAL.md')).decode();q254=rd(sup,member(sup,'/PT019-Q254-A00.md')).decode();q240=rd(q248,'inputs/PT019-Q240-A00-ADD1.md').decode();assert '752caa21' in q217 and '1.9' in q217 and '21ae8c3260ef4a597' in q240 and 'M2\u2013ALL' in q254
p=[r for r in dic(rd(s1,'result/final_pins.tsv')) if r['path'].endswith('lr7ip.py')];assert len(p)==1 and p[0]['expected_sha']==p[0]['actual_sha'] and p[0]['expected_sha'].startswith('752caa21')
# Exact archive pin for previous decision and latest approved test gate, no new runtime.
print(json.dumps({'manifest_checks':len(checks),'module_crosspins':len(pinrows),'original_rc0':len(rcs),'archived_v5_runs':len(receipts),'file_comparisons':len(comp),'certificate_records':sum(x[2] for x in certs),'unique_u_a_D':len(seen),'original_dispatch_records':sum(dim.values()),'old_family_matches':len(match),'old_family_uncompared':len(skips),'decision':'S003 T','new_solver_runs':0},sort_keys=True))
