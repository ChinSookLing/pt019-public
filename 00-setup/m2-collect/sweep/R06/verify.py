#!/usr/bin/env python3
"""PT019 R06 independent arithmetic/receipt checks. Python stdlib only; no network.
Use exact original ZIP inputs via --root. Output written only to --out.
"""
import argparse, csv, hashlib, io, math, re, sys, subprocess, tempfile, zipfile, importlib.util, random
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
p=argparse.ArgumentParser(); p.add_argument('--root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args(); root=a.root.resolve();out=a.out.resolve();out.mkdir(parents=True,exist_ok=True)
H=lambda x:hashlib.sha256(x).hexdigest()
def table(name,header,rows):
 with (out/name).open('w',encoding='utf8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header);w.writerows(rows)
def rows(b):return list(csv.DictReader(io.StringIO(b.decode()),delimiter='\t'))
def zz(data):return zipfile.ZipFile(io.BytesIO(data))
def member(z,s):
 ns=[n for n in z.namelist() if n==s or n.endswith('/'+s)];assert len(ns)==1,(s,ns);return z.read(ns[0])
checks=[]
def manifest(z,n,label):
 b=z.read(n);base=n.rpartition('/')[0];cnt=0
 for line in b.decode().splitlines():
  if not line.strip():continue
  sha,fn=line.split(maxsplit=1);fn=fn.lstrip('*');fn=fn.removeprefix('./');path=(base+'/' if base else '')+fn
  actual=H(z.read(path));assert sha==actual,(label,path,sha,actual);checks.append((label,path,sha,actual,'MATCH'));cnt+=1
 return cnt
def allmanifest(z,label,include=None):
 assert z.testzip() is None
 return sum(manifest(z,n,label) for n in z.namelist() if n.rsplit('/',1)[-1] in ('SHA256SUMS','SHA256SUMS.txt') and (include is None or include(n)))
files={
 'resume':root/'PT019-M2-SWEEP-RESUME.zip','r04supply':root/'PT019-R04-SUPPLY.zip','r05':root/'PT019-M2-SWEEP-R05.zip','supply':root/'PT019-R05-SUPPLY.zip',
 'cp06':root/'pt019_resume/sources/PT019-Q166-GPT-C-CP06.zip','t3':root/'pt019_resume/sources/PT019-Q173-GPT-C-T3-FINAL.zip'}
# Expected complete pins are read from separately delivered INPUT_SHA256SUMS at packaging time.
expected_pins={'resume':'7b5fbd9d68422d8771b3dc31b5d0828d13e7e280c5e2e840633d211053b111c8','r04supply':'a0000e753f2b33313d03210238c70e36c42df63c97cdbb9824d135b489d5c576','cp06':'d328a31e69620892a96dec560e6b925198875d17cbd751efe3524d25b61afa1c','r05':'89d63dd42b6f5ae23b21333d574e2aa7980eeb4bffb6f219a397a1faf1bf3d4e','supply':'cca7d7bc77f4f636c3ebd6e7c7633f03cf779e41dd26f199123987a1097d764d','t3':'9e716147c23ff6600aa1ebff55fc7916d4d12cbec3d343f44b84354e2b2ebb29'}
raw={k:v.read_bytes() for k,v in files.items()};pins=[]
for k,b in raw.items():
 sha=H(b);assert sha.startswith(expected_pins.get(k,''));pins.append((k,files[k].name,sha,len(b)))
Z={k:zz(b) for k,b in raw.items()};table('input_pins.tsv',['role','file','sha256','bytes'],pins)
assert manifest(Z['resume'],'SHA256SUMS.txt','resume')==6
assert manifest(Z['r04supply'],'SHA256SUMS.txt','R04 supply outer')==22
supply=Z['supply'];n_supply=allmanifest(supply,'R05 supply'); assert n_supply==70,(n_supply,)
# R05 and exact v2 list / R01 from resume.
allmanifest(Z['r05'],'R05');lstb=member(Z['resume'],'PT019-M2-SWEEP-LIST.zip');assert H(lstb)=='99844875a0b46c231b28a26701472028070ad560f41d3ffc58b6c9ac033e4ba9';lst=zz(lstb);allmanifest(lst,'v2')
lines=member(lst,'PT019-M2-SWEEP-LIST.md').decode().splitlines(); selected=[]
for line in lines:
 m=re.match(r'\| (S\d{3}) \|',line)
 if m and 23<=int(m[1][1:])<=29:selected.append([c.strip() for c in line.strip().strip('|').split('|')][:4])
assert len(selected)==7;table('frozen_rows.tsv',['id','row','cell','original_color'],selected)
r01=zz(member(Z['resume'],'PT019-M2-SWEEP-R01.zip'));allmanifest(r01,'R01');cp06=Z['cp06'];allmanifest(cp06,'Q166 CP06',lambda n:n.count('/')==1)
t3=Z['t3'];allmanifest(t3,'Q173 T3');cp04b=member(t3,'PT019-Q173-GPT-C.zip');assert H(cp04b)=='ca58343163c3c83b54c37fcbfa0bfdccf06c3c5d4e396812bef52d50a5461d17';cp04=zz(cp04b);allmanifest(cp04,'Q173 CP04')
# Crosscheck A00 handover and Q183 originals, not claimed as direct fresh A00 signatures.
hand=zz(supply.read('q182/PT019-Q182-HANDOVER.zip'));assert hand.testzip() is None
cross=[]
for fn in hand.namelist():
 bb=hand.read(fn);other=supply.read('q182/'+fn);assert bb==other;cross.append(('Q182 handover',fn,H(bb),H(other),'MATCH'))
q183=member(Z['r04supply'],'PT019-Q183-A00.md');assert H(q183)=='496a291203cf0bb32802ca47dbab3840534fcffdb52096a94e96539636beb2ba';q182=supply.read('q182/PT019-Q182-A00.md');cross.append(('Q182 adopted text','Q182-A00',H(q182),H(q182),'received transfer archived by Hesper'))
# Frozen input module, generator + actual local directed tests.
old=member(cp06,'inputs/supplements/umn/q052/umn.py');assert H(old)=='e1e0daeb2468f9c9a7883f45d655673ffde4a130138e48f330ef895d7c9e03c0';new=supply.read('q172/a02/umn_v2.py');assert H(new)=='60cd0040e8d1a97d8aa75a18e0341fa818f6c3f9b90189d20591649c5abc7824'
def load(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
with tempfile.TemporaryDirectory() as d:
 tmp=Path(d);(tmp/'umn.py').write_bytes(old);(tmp/'umn_v2.py').write_bytes(new);(tmp/'mk.py').write_bytes(supply.read('q172/a02/mk_umn_v2.py'))
 for i in (1,2):
  dst=tmp/f'new{i}.py';subprocess.run([sys.executable,'-I','-S','-B',str(tmp/'mk.py'),str(tmp/'umn.py'),str(dst)],check=True,capture_output=True);assert dst.read_bytes()==new;cross.append(('Q172 rebuild',str(i),H(new),H(dst.read_bytes()),'MATCH'))
 O=load('r06_umn_old',tmp/'umn.py');N=load('r06_umn_new',tmp/'umn_v2.py');ur=[]
 for k in (40,51,52,53,61,62,200,1100):
  x=2**k;S=[(x,1),(x+1,1),(2*x+1,2)]
  try: ow,ov=O.construct(S);oldstatus='RETURN';oldv=str(ov)
  except Exception as e:oldstatus=type(e).__name__;oldv=str(e)
  w,v=N.construct(S);assert v==[2,-1,1] and math.gcd(*map(abs,w))==1 and all(sum(x*y for x,y in zip(r,w))==t for r,t in zip(S,v))
  assert oldstatus==('RETURN' if k<=51 else 'OverflowError' if k==1100 else 'AssertionError')
  ur.append((k,oldstatus,oldv,str(v),max(map(abs,w)).bit_length(),'PASS local TEST'))
 table('umn_directed.tsv',['k','frozen_result','frozen_values_or_error','v2_values','w_max_bits','status'],ur)
 # Q179 exact pinned frozen m2_first and dependencies from Q162 delivery inside CP06.
 q162=zz(member(cp06,'inputs/stages/PT019-Q162-GPT-C-DELIVERY-v1.zip')); allmanifest(q162,'Q162 embedded',lambda n:n.count('/')==1)
 prefix='PT019-Q162-GPT-C-v1/inputs/src/frozen_q058/'; froot=tmp/'frozen'; froot.mkdir()
 for n in q162.namelist():
  if n.startswith(prefix) and not n.endswith('/'):
   dest=froot/n.removeprefix(prefix);dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(q162.read(n))
 assert H((froot/'m2_first.py').read_bytes())=='ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39'
 sys.path.insert(0,str(froot)); M=load('m2_first',froot/'m2_first.py');sys.path.pop(0)
 # Execute the exact original prefix through X0 only; full harness was not completed in the initial 20s trial.
 src=supply.read('q179/a02/srm179.py'); source_text=src.decode();prefix_text=source_text.split('\n# X1\n',1)[0];assert '# X0' in prefix_text
 (tmp/'srm179_x0_prefix.py').write_text(prefix_text,encoding='utf8')
 run=subprocess.run([sys.executable,'-I','-S','-B',str(tmp/'srm179_x0_prefix.py'),str(froot)],capture_output=True,text=True,timeout=20,check=True)
 assert run.stdout.strip()==supply.read('q179/a02/srm179.out').decode().splitlines()[0]
 (out/'q179_x0_replay.txt').write_text('scope=original prefix through X0; full X1-X5 not run\nrc=0\n'+run.stdout,encoding='utf8')
 # Direct frozen-kernel family, exact fractions, no floating point in bounds.
 fr=[]
 for p0 in range(5,3001):
  y=[-(2*p0+1),p0,2*p0-2];K=M.int_kernel([y],3);exp=[[-(p0-2),-(4*p0-7),p0-1],[-2,-6,1]];assert K==exp and all(sum(i*j for i,j in zip(y,z))==0 for z in K);ratio=F(max(abs(i) for z in K for i in z),max(map(abs,y)));assert ratio==F(4*p0-7,2*p0+1) and ratio<2;fr.append((p0,*y,*K[0],*K[1],str(ratio),'MATCH'))
 table('q179_family.tsv',['p','y0','y1','y2','K00','K01','K02','K10','K11','K12','ratio','status'],fr)
 # Check supplied two counterexample witnesses independently, at each iteration of original stage shape.
 def hist(y):
  y=list(y);n=len(y);W=[[int(i==j) for j in range(n)] for i in range(n)];result=[]
  while True:
   nz=[i for i,v in enumerate(y) if v];c=min(nz,key=lambda i:abs(y[i]));y[0],y[c]=y[c],y[0]
   for row in W:row[0],row[c]=row[c],row[0]
   for j in range(1,n):
    if y[j]:
     q=y[j]//y[0];y[j]-=q*y[0]
     for row in W:row[j]-=q*row[0]
   result.append((y[:],[r[:] for r in W]))
   if not any(y[1:]):return result
 z=[816,43,812,707];kr=[]
 for i,(v,W) in enumerate([ (z,[[int(j==l) for l in range(4)] for j in range(4)]) ]+hist(z)):
  val=abs(W[1][1])*abs(v[2])+abs(W[1][2])*abs(v[1]);kr.append((i,str(v),val,str(F(val,816))))
 assert any(F(t[3])>1 for t in kr);table('q179_K_witness.tsv',['round','values','numerator','ratio_to_p'],kr)
 mrows=[]
 for i,(v,W) in enumerate(hist([2769,1041065,-925746]),1):
  vals=[max(abs(row[c])*abs(v[0])+abs(row[0])*abs(v[c]) for c in range(1,len(v))) for row in W];mrows.append((i,*vals))
 assert any(any(b>a for a,b in zip(x[1:],y[1:])) for x,y in zip(mrows,mrows[1:]));table('q179_M_witness.tsv',['round','m0','m1','m2'],mrows)
# v9 receipt only; compare common historical hashes to archived R01 v10 outputs. .out differs due diagnostics.
sha_lines=supply.read('q172/hesper-swap/OUT.sha256').decode().splitlines();swap={line.split()[1]:line.split()[0] for line in sha_lines};assert len(swap)==30
rc=supply.read('q172/hesper-swap/rc.txt').decode();assert len(re.findall(r'\brc=0\b',rc))==7 and rc.strip().endswith('DONE')
comp=rows(member(r01,'result/v10_receipt_comparison.tsv'));assert len(comp)==60
rr=[]
for x in comp:
 if x['archived_round']=='1':
  fn=x['file'];assert fn in swap;match=swap[fn]==x['actual_T6_v10_U2_sha'];rr.append((fn,swap[fn],x['actual_T6_v10_U2_sha'],'MATCH' if match else 'DIFFERENT_VERSION'))
assert len(rr)==30;table('v9_v10_receipt_crosscheck.tsv',['file','v9_swap_receipt_sha','v10_T6_receipt_sha','status'],rr)
# Reproduce Q180 Hesper full arithmetic, not DeepSeek unread data.
def pol(coeff,x):return sum(F(c)*x**i for i,c in enumerate(coeff))
def parse_poly(s,var):
 # non-negative integer coefficients using simple + and variable powers; no eval
 acc=[0]*5
 for term in s.replace(' ','').split('+'):
  if var not in term:acc[0]+=int(term);continue
  c,_,powstr=term.partition(var);acc[int(powstr.removeprefix('^')) if powstr else 1]+=int(c.rstrip('*') or '1')
 return acc
uc=[]
for N,expected in ((6,[256,218,43,2,0]),(7,[300,255,49,2,0])):
 rs=[x for x in rows(member(cp06,'umn_primitive_cost.tsv')) if x['path_or_exit']==f'N{N} rank2 UMN' and x['kind']!='PARAM'];co=[sum(t[i] for t in [parse_poly(x['cost_formula'],'a') for x in rs]) for i in range(5)];assert co==expected;uc.append((N,len(rs),','.join(map(str,co)),'MATCH'))
table('q180_umn.tsv',['N','nonparam_rows','coeff_c0_to_c4','status'],uc)
br=[]
for i,x in enumerate(rows(member(cp06,'branch_polynomials.tsv')),2):
 for v in (8,32,128):
  actual=pol(x['coefficients_c0_to_c4'].split(','),v);assert actual==F(x[f'eval_{v}']);br.append((i,x['exit'],x['scope'],v,str(actual),'MATCH'))
assert len(br)==111;table('q180_branch.tsv',['line','exit','scope','x','value','status'],br)
cr=[]
for i,x in enumerate(rows(member(cp06,'cp06_composition.tsv')),2):
 c=[math.ceil(F(q)) for q in x['exact_coeff_c0_to_c4'].split(',')];assert c==list(map(int,x['integer_ceil_coeff_c0_to_c4'].split(',')));cr.append((i,x['kind'],x['N'],x['dim_L'],x['exit'],','.join(map(str,c)),'MATCH'))
assert len(cr)==54;table('q180_composition.tsv',['line','kind','N','dim','exit','ceil_coeff','status'],cr)
# F5 original 7 primitive groups vs independent scalar model at 4 points (degree <=3).
f5=rows(member(cp04,'f5_core_primitives.tsv'));assert len(f5)==7;F5c=[sum(int(r['cost_coeff_c0_to_c4'].split(',')[i]) for r in f5) for i in range(5)];assert F5c==[13146745,8542364,1851824,133952,0]
fs=[]
for v in (1,2,3,4,32,128):
 h=4*v+16;b=2*v+8;s=v+2;A=lambda n:n+1;M=lambda n:(n+1)**2;G=lambda n:(2*n+1)*M(n);Phi=lambda n:32*n**3+116*n**2+148*n+64
 # signed Euclid G(s) in CP04 uses (2s+1)M(s); modular inverse uses h=4s+16 (see original recalc pin).
 invh=4*s+16
 inv=(2*s+3)*(4*M(invh)+8*A(invh))+4*M(invh)+8*A(invh)
 vals=[20*G(h),(2*v+1)*M(h),(2*v+4)*M(h),2*inv,256*M(h),512*A(h),512*Phi(b)]
 for i,(r,val) in enumerate(zip(f5,vals),1):
  want=pol(r['cost_coeff_c0_to_c4'].split(','),v);assert val==want,(v,i,val,want);fs.append((v,i,r['operation'],str(val),'MATCH'))
 assert sum(vals)==pol(F5c,v)
table('f5_model_recheck.tsv',['v','row','operation','cost','status'],fs)
slots=rows(member(cp04,'f5_fraction_slot_audit.tsv'));sums=sum(int(r['call_cap'])*int(r['slots_per_call']) for r in slots[:-1]);assert sums==476<=512
# Reported exact conditional HNF output bound, do not replace intermediate 1053 bits.
P=954**2;assert P==910116 and P.bit_length()==20;table('hnf_and_f5_caps.tsv',['item','value','status'],[('954^2',P,'arithmetic MATCH; HNF assumptions inherited'),('HNF output bitlen',P.bit_length(),'MATCH'),('F5 fraction slots',sums,'476 <= 512'),('C_F5 coefficients',','.join(map(str,F5c)),'MATCH')])
# Recompute conditional Q172 S-UNR bounds from received formula with exact rational arithmetic.
cond=[]
for k in (F(1),F(3,2),F(2),F(3)):
 L4=52;H3=L4*k*130*L4;L3=3*H3;P1=L3*k*30*L3;mu=k*19
 mu2=4*mu*k*46*mu;L3b=3*mu2;P2=L3b*k*30*L3b;P3=3*mu2*k*46*mu2
 assert max(P1,P2,P3)<2**53;cond.append((str(k),str(P1),str(P2),str(P3),'conditional; SRM not proved'))
table('s_unr_conditional.tsv',['kappa','P1','P2','P3','status'],cond)
table('manifest_verification.tsv',['archive','member','expected','actual','status'],checks);table('cross_pins.tsv',['source','item','expected','actual','status'],cross)
print('supply_manifest_entries',n_supply,'manifest_entries_total',len(checks),'Q179 original X0 prefix 20000; family 2996; Q180 111/54; F5 42 model evaluations; historical swap 7 rc, 30 digests, cross-version matches',sum(r[-1]=='MATCH' for r in rr))
