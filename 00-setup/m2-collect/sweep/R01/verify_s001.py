import csv, gzip, hashlib, json, pathlib, posixpath, re, zipfile
from collections import Counter
from fractions import Fraction
R=pathlib.Path(__file__).resolve().parent
D=R/'result';D.mkdir(exist_ok=True)
def sha(b):return hashlib.sha256(b).hexdigest()
def table(name,cols,rows):
    with (D/name).open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(cols);w.writerows(rows)
p=R/'inputs/PT019-S001-SUPPLY.zip'; h=sha(p.read_bytes());assert h=='05cb18cd35445c6fd622f03b5bd5e0bc8018991a1d4d6869a4ce76b5c8dbec7f'
with zipfile.ZipFile(p) as z:
    assert z.testzip() is None
    verified=[]
    for mf in ['SHA256SUMS.txt','q009-l2full/SHA256SUMS.txt']:
        for line in z.read(mf).decode().splitlines():
            expected,f=line.split(maxsplit=1); n=posixpath.normpath(posixpath.join(posixpath.dirname(mf),f)); actual=sha(z.read(n));assert expected==actual,n; verified.append([mf,n,expected,actual,'MATCH'])
    table('s001_manifest.tsv',['manifest','member','expected','actual','check'],verified)
    prefix='q009-l2full/'
    expected=dict((n,h) for h,n in (l.split(maxsplit=1) for l in z.read(prefix+'outputs.sha256').decode().splitlines()))
    digest=hashlib.sha256(); keys=set(); kinds=Counter(); members=Counter(); T=Counter(); reachable=0; zero=0
    with z.open(prefix+'l2full.tsv.gz') as f,gzip.GzipFile(fileobj=f) as g:
        header=g.readline();digest.update(header);assert header.rstrip(b'\r\n').split(b'\t')==[b't',b'key',b'HNF',b'cone_x0',b'kind',b'eta',b'rho',b'T',b'reachable_u',b'members_tried']
        for t,line in enumerate(g):
            digest.update(line);fields=line.rstrip(b'\r\n').split(b'\t');assert len(fields)==10 and int(fields[0])==t,(t,fields)
            _,key,hnf,x,kind,eta,rho,tt,reach,mt=fields
            assert key not in keys,('duplicate stored key',t);keys.add(key)
            kinds[kind.decode()]+=1;members[int(mt)]+=1;T[int(tt)]+=1
            # Recorded rho is the reported margin; exact sign from numerator and denominator.
            rn,rd=(rho.split(b'/')+[b'1'])[:2];num,den=int(rn),int(rd);assert den>0 and num>=0
            zero+=num==0;reachable+=reach!=b'-'
    n=len(keys); assert n==983235;assert digest.hexdigest()==expected['l2full.tsv']
    assert kinds=={'LR2-SQ':n} and members=={6:n} and zero==0 and reachable==71377
    mid=(n+1)//2;cum=0
    for tv,count in sorted(T.items()):
        cum+=count
        if cum>=mid:median=tv;break
    assert (min(T),median,max(T))==(5,32,158)
    ranges=[]
    for line in z.read(prefix+'times.tsv').decode().splitlines():
        stamp,s,a,b,rc,sec=line.split('\t');assert rc=='rc=0' and sec.endswith('s');ranges.append((int(s),int(a),int(b),int(sec[:-1]),stamp))
    ranges.sort();assert len(ranges)==492 and [r[0] for r in ranges]==list(range(492));assert ranges[0][1]==0 and ranges[-1][2]==n and all(a<b for s,a,b,sec,stamp in ranges);assert all(x[2]==y[1] for x,y in zip(ranges,ranges[1:]));assert (min(r[3] for r in ranges),max(r[3] for r in ranges))==(646,1851)
    rec=json.loads(z.read(prefix+'latest.json'));assert rec['keys_done']==rec['of_keys']==n and rec['shards_done']==rec['of']==492 and rec['done'] and not rec['incident'] and not rec['stopped']
    assert sha(z.read(prefix+'summary.txt'))==expected['summary.txt'] and sha(z.read(prefix+'l2full.tsv.gz'))==expected['l2full.tsv.gz']
    replay=z.read(prefix+'replay.txt').decode();assert replay.splitlines()[0]=='REPLAY rows=100 diff=0 MATCH'; picks=list(map(int,replay.splitlines()[1].split(' ',2)[-1].split(',')));assert len(picks)==len(set(picks))==100 and all(0<=i<n for i in picks)
    table('s001_shards.tsv',['shard','start_inclusive','end_exclusive','seconds','timestamp'],ranges)
    table('s001_T_hist.tsv',['T','stored_rows'],sorted(T.items()))
    table('s001_observed.tsv',['metric','value','scope'],[
      ['outer_SHA',h,'received archive'],['outer_manifest_rows',11,'verified'],['inner_manifest_rows',9,'verified; overlaps outer'],['uncompressed_sha',digest.hexdigest(),'streamed gzip'],['stored_rows',n,'sequential indices 0..983234'],['distinct_serialized_key_strings',n,'byte uniqueness only; not canonical mathematical target keys'],['duplicate_serialized_key_strings',0,'observed rows only'],['LR2-SQ',kinds['LR2-SQ'],'recorded kind, not individual proof'],['zero_recorded_rho',zero,'exact numerator sign only'],['reachable_TEST',reachable,'non-dash reachable_u'],['members_tried_6',members[6],'recorded'],['T_min',min(T),'recorded'],['T_median',median,'recorded'],['T_max',max(T),'recorded'],['shard_log_intervals',len(ranges),'continuous record indices; not target-key proof'],['shard_rc_0',len(ranges),'archived exit status'],['replay_rows',len(picks),'historical receipt only; script absent'],['target_key_set_difference','NOT RUN','Q188 #7 requires target definition and independent checker'],['l2full.py','NOT INCLUDED','hash listed in historical receipt only']])
    print('S001',n,'unique stored key strings;',len(ranges),'logged shards;',len(verified),'manifest entries; target difference OPEN')
