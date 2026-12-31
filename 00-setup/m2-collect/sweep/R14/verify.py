#!/usr/bin/env python3
# PT019 M2 sweep R14. Standard library; read-only inputs, WEB OFF.
import argparse,ast,collections,csv,hashlib,io,itertools,json,math,re,subprocess,sys,tempfile,types
from fractions import Fraction as F
from pathlib import Path
from zipfile import ZipFile
assert __debug__
H=Path(__file__).resolve().parent; I=H/'inputs'
ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,default=H/'result');args=ap.parse_args();O=args.out.resolve();O.mkdir(parents=True,exist_ok=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
def table(n,head,data):
 with (O/(n+'.tsv')).open('w',encoding='utf8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(head.split('|'));w.writerows(data)
def rows(b):return list(csv.DictReader(io.StringIO(b.decode()),delimiter='\t'))
def run(p,args=(),cwd=None):
 q=subprocess.run([sys.executable,'-I','-S','-B',str(p),*map(str,args)],cwd=cwd,capture_output=True,timeout=75,check=True)
 assert not q.stderr,q.stderr
 return q.stdout
def expect(a,b):assert a==b,(str(a)[:300],str(b)[:300])
def parse_manifest(b):
 for l in b.decode().splitlines():
  if l.strip():
   v,n=l.split(maxsplit=1);yield v,n.removeprefix('*').removeprefix('./')
checks=[];stats=[]
def manifest(label,b,get):
 c=collections.Counter()
 for ex,n in parse_manifest(b):
  data=get(n)
  act=sha(data) if data is not None else ''
  st='PASS' if act==ex else 'NOT_SUPPLIED' if data is None else 'MISMATCH'
  checks.append((label,n,ex,act,st));c[st]+=1
 stats.append((label,sum(c.values()),c['PASS'],c['NOT_SUPPLIED'],c['MISMATCH']))
def pathget(d,n):
 p=d/n
 return p.read_bytes() if p.is_file() else None
def zipget(z,n):
 try:return z.read(n)
 except KeyError:return None
def zipmanifest(z,label):
 assert z.testzip() is None
 manifest(label,z.read('SHA256SUMS'),lambda n:zipget(z,n))
pins={'PT019-R13-SUPPLY.zip':'28684c5ae80ec3d28b1fe4c4ab62c7b4e0088c2a0efb0108dedb7a9d00cd12c5','PT019-M2-SWEEP-LIST.zip':'99844875a0b46c231b28a26701472028070ad560f41d3ffc58b6c9ac033e4ba9','cp02/family_height_layers.tsv':'749cf690d42754dc02dec6e90fae6180e02510768c5576b9273720674e43c605','m2_first.py':'ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39'}
for n,x in pins.items():expect(sha((I/n).read_bytes()),x)
table('source_pins','member|sha256',[(str(f.relative_to(I)),sha(f.read_bytes())) for f in sorted(I.rglob('*')) if f.is_file()])
with ZipFile(I/'PT019-M2-SWEEP-LIST.zip') as z:
 t=z.read(next(n for n in z.namelist() if n.endswith('LIST.md'))).decode()
 selection=[[v.strip() for v in l.strip('|').split('|')] for l in t.splitlines() if re.match(r'\| S0(6[6-9]|7[01]) \|',l)]
 expect(len(selection),6);table('frozen_rows','id|row|item|status',selection)
with tempfile.TemporaryDirectory(prefix='pt019-r14-') as td:
 T=Path(td);Q=T/'supply';Q.mkdir()
 with ZipFile(I/'PT019-R13-SUPPLY.zip') as z:assert z.testzip() is None;z.extractall(Q)
 manifest('R13 supply',(Q/'SHA256SUMS.txt').read_bytes(),lambda n:pathget(Q,n))
 for f in sorted(Q.rglob('SHA256SUMS')):
  manifest(str(f.relative_to(Q)),f.read_bytes(),lambda n,f=f:pathget(f.parent,n))
 manifest('Q223 TABLES-RUN2',(Q/'q223/TABLES-RUN2.sha256').read_bytes(),lambda n:pathget(Q/'q223',n))
 zz={}
 for f in sorted(Q.rglob('*.zip')):
  z=ZipFile(f);zz[f.name]=z;zipmanifest(z,f.name)
 # Cross-directory source checks omitted by historical Q236 SUPP. Original .out files
 # from R09 were stored under hesper-h1/h2, not renamed or regenerated.
 z=zz['PT019-Q236-SUPP.zip'];pre='02-m2/q029/q214/a02/'
 def q214get(n):
  b=zipget(z,pre+n)
  if b is not None:return b
  return pathget(I/'q214',n.replace('run1/','hesper-h1/').replace('run2/','hesper-h2/'))
 manifest('Q214 cross-directory recovered',z.read(pre+'SHA256SUMS'),q214get)
 zadd=zz['PT019-Q236-S2-ADDENDUM.zip'];z2=zz['PT019-Q236-S2.zip']
 manifest('S2 addendum cross-check',zadd.read('inputs/S2-SHA256SUMS'),lambda n:zipget(z2,n))
 for n in ['PT019-Q236-S1.zip','PT019-Q236-SUPP.zip']:
  expect(zz['PT019-Q236-S1-FINAL.zip'].read('inputs/'+n),next(Q.rglob(n)).read_bytes())
 for n in ['PT019-Q236-S2-SUPP.zip','PT019-Q236-S3-INPUT.zip']:
  zp=zadd if n.endswith('S2-SUPP.zip') else zz['PT019-Q236-S3.zip']
  expect(zp.read('inputs/'+n),next(Q.rglob(n)).read_bytes())
 missing=[r for r in rows((I/'R13_manifest_verification.tsv').read_bytes()) if r['status']=='NOT_SUPPLIED']
 expect(len(missing),5)
 for r in missing:
  act=sha((Q/r['member']).read_bytes());expect(act,r['expected']);checks.append(('R13 Q227 previous missing',r['member'],r['expected'],act,'PASS'))
 stats.append(('R13 Q227 previous missing',5,5,0,0))
 table('manifest_verification','manifest|member|expected|actual|status',checks)
 table('manifest_summary','manifest|entries|pass|missing|mismatch',stats)
 assert all(r[-1]=='PASS' for r in checks),[r for r in checks if r[-1]!='PASS']
 # S059: original table generator exact replay against actual CP02/04 source tables.
 rec=T/'c3_layers.tsv'
 run(Q/'q223/gen/mk_c3.py',[I/'cp02',I/'cp04',rec]);expect(rec.read_bytes(),(Q/'q223/c3_layers.tsv').read_bytes())
 cr=rows(rec.read_bytes());expect(len(cr),29)
 gr=collections.Counter(r['config'] for r in cr);expect(sorted(gr.values()),[7,11,11])
 table('S059_c3_replay','config|rows|sha256|status',[(k,v,sha(rec.read_bytes()),'MATCH original Q223') for k,v in gr.items()])
 x=[r for r in cr if r['N']=='7' and r['dim_L']=='1' and r['current_rank']=='2'];expect(len(x),2)
 assert all(r['A_bits(a_A)']=='1391' and r['rank2_W_bits(speed)']=='2783' for r in x)
 # S066/S069: k231, k233 actual replay. k225 original output compared independently.
 a=T/'s2';a.mkdir();z2.extractall(a);replays=[]
 for k in ['k231','k233']:
  p=a/'inputs'/(k+'.py');argv=[a/'frozen'] if k=='k233' else []
  got=run(p,argv);ref=(a/'inputs'/(k+'.out')).read_bytes();expect(got,ref);(O/(k+'.out')).write_bytes(got)
  replays.append((k,sha(got),sha(ref),'MATCH'))
 got=run(Q/'q237/a02/k237.py');expect(got,(Q/'q237/a02/k237.out').read_bytes());(O/'k237.out').write_bytes(got);replays.append(('k237',sha(got),sha((Q/'q237/a02/k237.out').read_bytes()),'MATCH'))
 table('script_replay','script|new_sha|old_sha|status',replays)
 def polys(b):
  ans={}
  for line in b.decode().splitlines():
   m=re.search(r'TOTAL\(solve\)\s+deg (\d+): (.+)$',line)
   if m:
    degree=int(m[1]);v=[int(term.split('*')[0]) for term in m[2].split(' + ')];expect(len(v),degree+1);ans[degree]=v
  return ans
 np=polys((O/'k231.out').read_bytes());op=polys((I/'k225.out').read_bytes())
 ratio=[]
 for deg,mod,rounded in [(3,'C2',724853493193),(4,'V2',1023513831136)]:
  for j,(n,d) in enumerate(zip(np[deg],op[deg])):
   err=2*(10**12*n-rounded*d);assert abs(err)<d
   ratio.append((mod,j,n,d,str(F(n,d)),rounded,err,d,'MATCH'))
 expect(len(ratio),9)
 table('S066_ratios','model|degree|new|old|exact_ratio|rounded_times_1e12|2_scaled_error|denominator|status',ratio)
 # S067: exact half-open exponent interval and source generator confirmation.
 val=2*3*F(3,2)**2;assert 2**3<val<=2**4
 expect(val,F(27,2))
 code=(a/'inputs/k231.py').read_text()
 # Source locator rather than assume the prose error was a numeric implementation error.
 hits=[(i,code.splitlines()[i-1]) for i in range(68,81)]
 ck=next(n for n in ast.parse(code).body if isinstance(n,ast.FunctionDef) and n.name=='ck')
 ckenv={};exec(compile(ast.Module(body=[ck],type_ignores=[]),'k231 ck','exec'),ckenv);expect(ckenv['ck'](3),4)
 table('S067_c3','quantity|exact_value|status',[('2*3*(3/2)^2',str(val),'exact'),('2^3',8,'insufficient'),('2^4',16,'adopted by Q234'),('c3',4,'old text X; numerical tables unchanged')])
 table('S067_source_locator','line|text',hits)
 # S069 S1 independent arithmetic and original raw records (not process rerun).
 z1=zz['PT019-Q236-S1-FINAL.zip'];cert=rows(z1.read('result/certificate_details.tsv'));expect(len(cert),7592)
 def margin(u,a,d):return min(7*min(a*v%d,d-a*v%d)-d for v in u)
 cs=collections.Counter();raw=[]
 for r in cert:
  u=ast.literal_eval(r['u']);aa=int(r['a']);D=int(r['D']);assert len(u)==6 and 0<aa<D
  m=margin(u,aa,D);assert m>=0;expect(int(m==0),int(r['eq']))
  cs[(r['archive'],r['round'],r['job'],r['record_kind'])]+=1
  raw.append((r['archive'],r['round'],r['job'],r['record_kind'],r['row'],m,'PASS'))
 table('S069_certificate_check','config|round|job|kind|row|min_margin|status',raw)
 table('S069_certificate_summary','config|round|job|kind|count',[( *k,v) for k,v in sorted(cs.items())])
 # Cross-check Ax and closure directly from original per-job r7 TSV.
 xx=0
 for n in sorted(z1.namelist()):
  if n.startswith('result/jobs/') and n.endswith('.r7.tsv'):
   for r in rows(z1.read(n)):
    u=ast.literal_eval(r['u']);A=ast.literal_eval(r['A']);x=ast.literal_eval(r['x']);aa=int(r['a']);D=int(r['D'])
    expect([sum(v*w for v,w in zip(row,x)) for row in A],list(u));assert 0<aa<D and margin(u,aa,D)>=0;xx+=1
 runtime=rows(z1.read('result/runtime_receipts.tsv'));expect(len(runtime),20)
 assert all(r['rc']=='0' and r['family_builds']=='0' for r in runtime)
 caps=[r for r in runtime if r['RLIMIT_AS_KiB']!='none'];expect(len(caps),12)
 assert all(int(r['RLIMIT_AS_KiB'])==2097152 and int(r['peak_RSS_KiB'])<2097152 for r in caps)
 for r in runtime:
  if r['archive']=='224' and r['job']=='edge':
   expect([int(r[k]) for k in ['LR7_solve','FP1_HIT','LR7_eq','independent_LR7_certificates']],[1014,838,1791,1852])
 cmp=rows(z1.read('result/scoped_cmp218.tsv'));expect(sum(int(r['units']) for r in cmp),7792);assert all(r['MISMATCH']=='0' for r in cmp)
 dr=rows(z1.read('result/double_replay.tsv'));expect(len(dr),45);assert all(r['normalized_round1_sha']==r['normalized_round2_sha'] for r in dr)
 table('S069_S1_receipts','metric|value|scope',[('actual runs',20,'historical rc=0'),('2GiB runs',12,'historical limits'),('max capped RSS KiB',max(int(r['peak_RSS_KiB']) for r in caps),'historical'),('serialized certs',len(cert),'new integer recheck'),('raw R7 rows Ax=u',xx,'new direct original TSV recheck'),('cmp units',7792,'historical no mismatch'),('dual comparisons',45,'historical')])
 # S069 S2 original exact equality records, actual k231/k233 replay above.
 eq=[]
 for n in ['K5_exact_coefficients','K6_coeffmax','GA_all_fields']:
  rr=rows(z2.read('result/'+n+'.tsv'))
  assert all(r['independent']==r['frozen'] and r['status']=='MATCH' for r in rr)
  eq.append((n,len(rr),'MATCH archived exact values'))
 table('S069_S2_tables','table|rows|status',eq)
 # S069 S3 all 12,035 archived per-GSO records, explicit 2 guard probes separate.
 z3=zz['PT019-Q236-S3.zip'];g=rows(z3.read('result/gso_per_call.tsv'));expect(len(g),12035)
 sums=collections.defaultdict(collections.Counter)
 g_rows=[]
 for r in g:
  m=int(r['basis_rows']);n=int(r['columns']);P=m*(m-1)//2;expect(n,m+1)
  ex={'_mul':2*n*P+m*n,'_add':n*P+m*n,'_sub':n*P,'_div':P,'core':P*(4*n+1)+2*m*n,'cons':2*m+m*n+P*(n+1),'copy':P,'__bool__':P}
  for key,value in ex.items():expect(int(r[key]),value)
  key='B7' if r['mode']=='B7' else 'guard_probe' if r['mode']=='guard_probe' else 'B5'
  sums[key].update(ex);sums[key]['calls']+=1;sums[key]['gcd']+=int(r['fraction_gcd_calls'])
  g_rows.append((r['mode'],r['invocation'],r['phase'],m,n,P,ex['core'],ex['cons'],'MATCH'))
 expect([sums[k]['calls'] for k in ['B5','B7','guard_probe']],[11663,370,2])
 expect([sums[k]['copy'] for k in ['B5','B7']],[30413,830])
 table('S069_gso_per_call','mode|invocation|phase|m|n|P|core|int_construction|status',g_rows)
 table('S069_gso_totals','group|calls|core|int|D1|D2|observed_gcd',[(k,v['calls'],v['core'],v['cons'],v['copy'],v['__bool__'],v['gcd']) for k,v in sorted(sums.items())])
 inv=[]
 for tag in ['B5','B7']:
  rr=rows(z3.read('result/'+tag+'_per_invocation.tsv'))
  expect(len(rr),678 if tag=='B5' else 36)
  for r in rr:
   m,sw,s1,s2=[int(r[k]) for k in ['basis_rows','sw','s1','s2']]
   expect(sw,s1+s2)
   lll=2*(sw+1) if m==2 else 2*s1+5*s2+5
   expect(int(r['L428'])+int(r['L430']),lll)
   exact=lll
   if tag=='B5':
    expect(int(r['G_lll34']),lll)
    exact+=2+int(r['R1'])+int(bool(int(r['S2']) and int(r['Lv2']) and int(r['R2'])))
   expect(exact,int(r['G_'+tag]));expect(int(r['D1']),exact*m*(m-1)//2);expect(int(r['D2']),int(r['D1']))
   inv.append((tag,r.get('mode','B7'),r['record'],m,sw,s1,s2,lll,exact,'MATCH'))
 table('S069_invocation','slot|mode|record|m|sw|s1|s2|G_lll|G_total|status',inv)
 # 41 segment source table + Q247 unique closure/event pin.
 ledger=rows((Q/'q235/q235-chain-ledger.tsv').read_bytes());expect(len(ledger),41);expect(len(set(r['id'] for r in ledger)),41)
 table('S069_ledger','id|file|lines|status',[(r['id'],r['file'],r['lines'],'archive; not fresh full binding') for r in ledger])
 exact_key=z3.read('inputs/ledger_sources/q210/g2cl7_v4.py');expect(sha(exact_key),'e87706427e75f15974c24b83238ec016488927589e601eea8526751cf5eceebb')
 lines=exact_key.decode().splitlines();assert 'sort' in lines[67] and 'int_kernel' in lines[73]
 table('S069_key_source','line|source',[(n,lines[n-1]) for n in range(60,75)])
 # S070 independent DeepSeek check of Gate, tail, coefficient source,
 # not a substitute for partial-read receipts.
 c02=(742,350,42);c05=(650,310,36)
 tail=[(d,tuple(3*c02[i]+c05[i] for i in range(3)) if d<=3 else tuple(2*c02[i]+c05[i] for i in range(3)),tuple(c05[i]+(c02[i] if d<=3 else 0) for i in range(3))) for d in range(1,6)]
 for d,full,alt in tail:expect(full,(2876,1360,162) if d<=3 else (2134,1010,120));expect(alt,(1392,660,78) if d<=3 else c05)
 table('S070_tail','dim|T_adopted_coeffs|T_alternative_coeffs',tail)
 kt=(O/'k237.out').read_text()
 def coeffline(prefix,deg,variable):
  for l in kt.splitlines():
   if l.strip().startswith(prefix+' deg '+str(deg)+':'):
    return [int(t.split('*')[0]) for t in l.split(': ',1)[1].split(' + ')]
  raise AssertionError(prefix)
 p6=coeffline('P06',4,'B');p7=coeffline('P07',4,'B');expect(p6[4],38793630201984)
 # k237 reports V2 LR7 output in b; B=b+1 leaves leading coefficient unchanged.
 l=[l for l in kt.splitlines() if l.strip().startswith('K*^LR7')][-1]
 k4=int(re.search(r'(\d+)\*b\^4',l)[1]);expect(p6[4]+p7[4],k4)
 table('S070_v2_leading','P06_b4|P07_b4|sum|Kstar_b4|status',[(p6[4],p7[4],p6[4]+p7[4],k4,'MATCH Q240 correction')])
 # Gate equivalence for every residue tuple; negative and zero representatives.
 count=0
 for u in itertools.product(range(-3,4),repeat=6):
  expect(all(v%7!=0 for v in u),margin(u,1,7)>=0);count+=1
 expect(count,117649)
 table('S070_gate','residue_tuples|gate_coeffs|status',[(count,(96,24),'MATCH; fixed certificate domain')])
 # S071: actual frozen functions, wrappers count reached precheck and GSO sites.
 c6=(a/'frozen/02-m2/q029/q178/chain6_v10.py').read_text().splitlines(keepends=True)
 expect(sha(''.join(c6).encode()),'33ab17e79e666543dcdce9a5928b38540bc546a7b74b5d80d7006d7f38bf7f60')
 m2=(I/'m2_first.py').read_text();tree=ast.parse(m2);fn=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='rank_exact')
 ns={'Fr':F};exec(compile(ast.Module(body=[fn],type_ignores=[]),str(I/'m2_first.py'),'exec'),ns);rank=ns['rank_exact']
 env={'F':F,'gcd':math.gcd,'dot':lambda a,b:sum(p*q for p,q in zip(a,b))}
 exec(''.join(c6[400:409]+['\n']+c6[434:441]),env);orig=env['gso']
 cases=[('E0',[[0,0,0],[0,0,1]],[1,0,0],False,0,0),('E1',[[1,0,0],[0,0,1]],[1,0,0],False,0,0),('E2',[[0,1,0],[0,2,0]],[1,0,0],False,1,0),('E3',[[0,2,0],[0,0,1]],[1,0,0],False,1,1),('E4',[[0,2,0],[0,0,1]],[2,0,0],False,1,1),('E5',[[0,1,0],[0,0,1]],[1,0,0],True,1,1)]
 pre=[]
 for label,B,x,valid,rc,gc in cases:
  ct=collections.Counter()
  def rr(B):ct['rank']+=1;return rank(B)
  def gg(B):ct['gso']+=1;return orig(B)
  def gcd_call(*xs):ct['gcd']+=1;return math.gcd(*xs)
  env['M']=types.SimpleNamespace(rank_exact=rr);env['gso']=gg;env['gcd']=gcd_call
  act=env['rel_valid'](B,x);expect(act,valid);expect(ct['rank'],rc);expect(ct['gso'],gc)
  expect(ct['gcd'],int(label in ['E4','E5']))
  pre.append((label,B,x,act,ct['rank'],ct['gso'],ct['gcd'],'local direct helper; not natural dispatch'))
 table('S071_precheck','exit|B|x|returned|rank_calls|gso_calls|explicit_gcd_calls|scope',pre)
 # E4 synthetic x nonprimitive demonstrates helper failure only, not legal chain reachability.
 gtruth=[]
 for r1,s2,lv2,r2 in itertools.product([0,1],repeat=4):
  exact=2+r1+(s2 and lv2 and r2);old=3+(s2 and lv2);assert exact<=old<=4
  gtruth.append((r1,s2,lv2,r2,exact,old,old-exact))
 table('S071_truth_table','R1|S2|Lv2|R2|non_LLL_exact|old_upper|difference',gtruth)
 print('R14 TEST: all checks PASS; manifest records',len(checks),'results',len(list(O.iterdir())))
