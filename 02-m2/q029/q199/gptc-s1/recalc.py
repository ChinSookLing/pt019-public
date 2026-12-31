#!/usr/bin/env python3
"""Q199 S1: offline deterministic table audit; TEST only. No full-chain replay.
Run python3 -I -S -B recalc.py [output_directory]. Frozen inputs read-only.
"""
from pathlib import Path
from zipfile import ZipFile
from fractions import Fraction as F
from collections import Counter
from math import comb, gcd
import ast,csv,hashlib,io,re,sys
ROOT=Path(__file__).resolve().parent; IN=ROOT/'inputs'; OUT=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else ROOT/'result'; OUT.mkdir(parents=True,exist_ok=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha((IN/'PT019-Q199-PACK.zip').read_bytes())=='9d75e04ab2569b7b09de4496e66c4bc88ee64ae7fa31e0bd942815bb66b67856'
z=ZipFile(IN/'PT019-Q199-PACK.zip')
assert z.testzip() is None
read=lambda p:z.read(p).decode('utf-8')
def rows(s):return list(csv.DictReader(io.StringIO(s),delimiter='\t'))
def q(p):return rows(read(p))
def ref(p):return rows((IN/'ref'/p).read_text())
def tab(p,header,data):
 with (OUT/(p+'.tsv')).open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header.split('|'));w.writerows(data)
verification=[]
for x in rows((IN/'reference_provenance.tsv').read_text()):
 assert sha((IN/x['copy']).read_bytes())==x['member_sha'],x
 verification.append(('prior delivery manifest member',x['copy'],x['member_sha'],'MATCH','parent archive pin recorded; full parent archive not needed on rerun'))
for d in ['q198/a02','q198/a05','q198/a10','frozen_q058']:
 for ln in read(d+'/SHA256SUMS').splitlines():
  h,p=ln.split(maxsplit=1);p=d+'/'+p.removeprefix('*').removeprefix('./')
  if p not in z.namelist():
   assert d=='frozen_q058'; verification.append(('upstream manifest subset',p,h,'ABSENT','not in Q199 package; not asserted verified'));continue
  assert sha(z.read(p))==h,p;verification.append(('Q199 embedded manifest',p,h,'MATCH',''))
# Verify the exact numbered source bundle against previously pinned CP2 source bytes.
text=read('q198/cl7chain_v4-src-7files.txt'); blocks=re.split(r'^===== (\w+\.py)  sha256 ([0-9a-f]{64}) =====\s*\n',text,flags=re.M)
assert len(blocks)==22,len(blocks)
for i in range(1,len(blocks),3):
 name,h,body=blocks[i:i+3];p=IN/'src'/name; assert sha(p.read_bytes())==h
 ls=p.read_text().splitlines(); numbered=[(int(m.group(1)),m.group(2)) for l in body.splitlines() if (m:=re.match(r'^\s*(\d+)\t(.*)$',l))]
 assert len(numbered)==len(ls) and all(ls[n-1]==s for n,s in numbered),name
 verification.append(('seven-file source',name,h,'MATCH','numbered lines match CP2 bytes'))
B={int(r['ordinal']):r for r in q('q196/b69_sites.tsv')}; G={int(r['ordinal']):r for r in q('q194/gap_classification.tsv')}
assert len(B)==69 and all(B[i]['site_id']==G[i]['site_id'] and G[i]['category']=='b' for i in B)
seats={}; reply={}
for seat,fn,h in [('A02','b65_A02_opus.tsv','c8302948ddf8c6449175757d204d97fbb150e0a6e06677305f9231f5e80eeb6f'),('A05','b65_A05_deepseek.tsv','63b3a1d1ac717b1a0b390e1afe270aa279edb7b50a6415a3c1992d13c082b213'),('A10','b65_A10_qwen.tsv','7341cd9956c7e86dfeca9eddc515496f390441c7abf30595acecbdc75ec26ffa')]:
 p='q198/'+fn; assert sha(z.read(p))==h; verification.append(('seat split',p,h,'MATCH','Q198 pin'))
 for r in q(p):
  i=int(r['ordinal']);assert i not in seats and r==B[i],i;seats[i]=seat
for p in ['q198/a02/b65_A02_opus_198.tsv','q198/a10/b65_A10_qwen_reply.tsv']:
 for r in q(p):
  i=int(r['ordinal']);assert B[i]['site_id']==r['site_id'];reply[i]=r
assert len(seats)==65 and Counter(seats.values())=={'A02':35,'A05':8,'A10':22}; signed=set(B)-set(seats); assert signed=={374,377,378,387}
assert sha((IN/'ref/PT019-Q177-GPT-C-CP02/primitive_cost.tsv').read_bytes())=='6e21ac4ca1def8b165cf8c4d789a6faa41f445bf3328adcd738c39bfafed5c3c'
counts=Counter()
for r in ref('PT019-Q190-A06-CP2/g6_counts.tsv'):counts[r['site_id']]+=int(r['executions'])
S={r['site_id']:r for r in ref('PT019-Q190-A06-CP2/g6_sites.tsv')}
for i,r in B.items():
 assert counts[r['site_id']]==int(r['observed_executions']) and S[r['site_id']]['source_expr']==r['source_expr'],i
 assert sha((IN/'src'/r['file_line'].split(':')[0]).read_bytes())==r['version_sha256']
 # span index independently reconstructed from source location ID
 m=re.search(r':(\d+):(\d+)-(\d+):(\d+):\d+$',r['site_id']); assert m
 l,c,ll,cc=map(int,m.groups()); src=(IN/'src'/r['file_line'].split(':')[0]).read_text().splitlines()
 assert l==ll and src[l-1][c:cc]==r['source_expr'],(i,src[l-1][c:cc],r['source_expr'])
tab('input_verification','kind|path|sha256|status|scope',verification)
tab('set_reconciliation','ordinal|site_id|seat|Q194_class|CP2_executions|disposition',[(i,B[i]['site_id'],seats.get(i,'Q197'),G[i]['category'],counts[B[i]['site_id']],'S1 audit' if i in seats else 'already signed by Q197; not recharged') for i in sorted(B)])
# Exact old ledger row locators. They are candidate accounting rows, not signatures.
route=ref('PT019-Q173-GPT-C/route_components.tsv'); rc=ref('PT019-Q173-GPT-C-CP02/rank_basis_cost.tsv'); ec=ref('PT019-Q173-GPT-C-CP02/entry_cost.tsv')
def old(component):
 a=[str(j) for j,r in enumerate(route,2) if r['N']=='7' and r['component']==component];assert a,component
 return 'Q173 CP04 route_components.tsv rows '+','.join(a)+' ['+component+']'
def tableloc(name,field,val):
 rr=ref('PT019-Q173-GPT-C-CP02/'+name+'.tsv');a=[str(j) for j,r in enumerate(rr,2) if r.get('N')=='7' and r.get(field)==val and ('LH' in str(r.get('profile',r.get('profile_or_route',''))))];assert a,(name,val)
 return 'Q173 CP02 '+name+'.tsv rows '+','.join(a)
BOX=old('fixed boxes'); LIFT=old('lifts and integer checks'); FR=old('full lift rank (one call)'); BR=old('basis_rows greedy rank'); TOP=old('top kernel/HNF'); SOL=old('readout solve or HNF 2x2'); DOM=old('K1 and dispatch domain')+'; '+old('rank2 domain and threshold'); PRE=old('UMN-r7 pre-W6'); W6=old('W6 nine-exit coefficient max')+'; Q166 CP06 w6_adapters.tsv entry=w6/certify, nine exits incl Q173 mixed planes'; REL=old('kernel x')+'; '+old('LLL/Lagrange + rank'); ZR=old('ZR readout')+'; '+old('ext_unit'); CL=old('ZR closure + failure checks'); C3=old('C3 (both hit/fail charged)'); LR=old('LR2-SQ formula and integer closure'); KEY=old('HNF keys and saturation'); UM=old('UMN rank2 integer')+'; Q166 CP06 umn_primitive_cost.tsv N7 rows';
H=(3,2,1,0,0); W=(4,3,2,1,1); E=(1,1,1,1,1); H123=(1,1,1,0,0); D5=(0,0,0,0,1); D4=(0,0,0,1,0); R0=(5,4,3,2,2); Rs=((5,2),(4,2),(3,2),(2,),(2,2)); UC=(3,3,3,2,4); GC=(2,2,2,1,3); AC=tuple(len(t) for t in Rs)
sm=lambda fn:tuple(sum(fn(r) for r in rr) for rr in Rs); mul=lambda v,c:tuple(x*c for x in v)
# map each exact source station; counts are valid frozen dispatch maximum, not observed count.
# each tuple: name, action, per-dispatch count vector, local count/trigger, operand width, raw temp, owner slot, delta/remaining.
D={}
def put(i,n,action,cnt,local,width,raw,slot,delta):D[i]=(n,action,cnt,local,width,raw,slot,delta)
put(47,'W6_selector','EDGE',W,'1 per successful a49_w6; includes 240 high or 86 rank2','normalized 5-vector <=max(V,5); branch certificate width Q166','callee-specific',''+W6,'0 at edge; actual arithmetic owned once by W6; loader once')
for i in [48,50,53]:put(i,'diag_W6_counter','DIAG',W,'1 per successful a49_w6; distinct counters','p=bitlen(N_proc+1)','p+1','Q194 diagnostic residual; not R7','A(p) each; dictionary/key runtime separate; history bound needed')
put(55,'diag_MAXIN','DIAG',W,'1 per successful a49_w6','p=max(bitlen(V),bitlen(MAXIN_history))','p','Q194 diagnostic residual','A(p); prior max not current V alone')
put(69,'diag_distinct','DIAG',E,'1 per valid rank2 w6_time after rejection guards','p=bitlen(N_proc+1)','p+1','Q194 diagnostic residual','A(p); bucket string runtime')
put(86,'W6_rank2_adapter','EDGE',E,'1 per rank2 certify; no call if ZR early hit','V raw; normalized <=max(V,5)','callee-specific',W6,'0 edge; 86 subset of 47, do not charge W6 twice')
put(139,'LR2_mod_inverse','COMPONENT',E,'1 only LR2-SQ and s!=0 and |s|!=1; never R7','k=bitlen(max(|s|,|p|)); base<S','abstract inverse H=4(k+1)+16',LR+'; Q173 CP04 recalc.py:95-99,285-298; lr2_widths.tsv raw k*inverse','existing invcost(k+1) candidate; pow C implementation OPEN; p%S separate station')
put(148,'lift_scan','RECONCILE',E,'1 outer dimL; dim4 separate g7.dispatch repeats','u width w; y 3; h<=5; partial S<=w+5','S, q, check dot <=w+8',LIFT+'; '+tableloc('entry_cost','operation','lifts'),'arithmetic scan covered by aggregate; in_V/index control replacement reserve; hash runtime')
put(149,'lift_rank','COMPONENT',E,'1 if lv nonempty (legal successful dispatch); dim4 repeats separately','5-bit integer input <=295240 x6; <=6 pivots','4^6*5+(4^6-1)/3=21845',FR+'; '+tableloc('rank_basis_cost','site','full lift rank (one call)'),'already priced broad rank contract; allocation/control runtime OPEN')
put(151,'dom_check_u','EDGE',E,'1 dispatch entry; need_gcd=True','w; gcd <=w','gcd primitive',DOM,'0 edge; body check_u separately in domain_contract')
put(152,'entry_fold','COMPONENT',E,'1 after check_u; <=15 pairs; actual fold/has_relation','w+1 modulus, prefix <=w+4','w+5',BOX+'; entry_boxes.tsv 7.0a','slot arithmetic count independently recomputed; hash/list runtime OPEN')
put(153,'d_fails_all','COMPONENT',E,'1 after entry; 15*59049 box visits','dot width w+5; CI coefficient and THR fixed','threshold comparison raw <=2*500+1',BOX+'; entry_boxes.tsv 7.0b','429-bit observed is not Boolean width; exact constants separately; internal attribution of peak OPEN')
put(154,'dimL','EDGE',E,'1 after E7 and all not-(d)','callee 148/149','callee-specific',LIFT+'; '+FR,'0 edge')
put(159,'basis_rows','COMPONENT',H123,'1 dim1..3; <=295240 greedy tests of <=6x6','5-bit; beta=21845','raw <=2*beta+1',BR+'; '+tableloc('rank_basis_cost','site','basis_rows greedy rank'),'selection cost covered by broad rank candidate; sort/key runtime separate')
put(160,'top_kernel','COMPONENT',H123,'1 dim1..3; m=6,R=d; alpha<=58','per row IE U,AU,q','CP02 kernel_recurrence temp_bits',TOP+'; CP02 kernel_recurrence.tsv route 7.d.LH','already charged exact recurrence; keep output and temporaries separate')
put(161,'top_solve','COMPONENT',H123,'1 after kernel; solve 6 x r augmented r+1','a0,w; x via Cramer','4^r*max(a0,w)+(4^r-1)/3; final division 2x',SOL+'; Q173 CP04 recalc.py:232-238; chain6.py:34-49','existing broad full-row solve; do not charge CL6; allocation/implementation residual')
for i,ns,ct,loc in [(162,'chain_zr',H123,'g2cl7:93-120'),(165,'rank2_certify_dim4',D4,'threefcl7:48-58'),(173,'reduce12',D5,'threefcl7:28-46'),(174,'rank2_certify_dim5',D5,'threefcl7:48-58')]:put(i,ns,'EDGE',ct,'once only selected dispatch branch', 'callee-specific','callee-specific',loc+'; Q173 route_components respective family','0 edge; internal components separate')
put(184,'diag_DOM_count','DIAG',UC,'1 each check_u; <=4 per dispatch; cold count starts 0','p=bitlen(4N_proc+1)','p+1','Q194 diagnostic residual','A(p) per increment; dict/runtime OPEN')
for i,n,fn,local,width,raw in [(185,'dom_rank_ctor',lambda r:6*r,'6r explicit int constructors per rank','a','a; denominator=1'),(186,'dom_rank_pivot_cmp',lambda r:6*r-r*(r-1)//2,'full-rank pivot search; bound <=6r on rejected/rank-deficient matrices','h_j','<=2h_j+1 under Phi'),(189,'dom_rank_filter_cmp',lambda r:5*r,'exactly 5 filters per accepted pivot; <=5r','h_j','<=2h_j+1'),(190,'dom_rank_div',lambda r:5*r,'U<=5r updates; 1 division each','h_j','<=2h_j; output <=2h_j'),(191,'dom_rank_sub',lambda r:5*r*r,'U*r full-row subtractions','3h_j and h_j','<=4h_j+1; reduction <=4h_j+1'),(192,'dom_rank_mul',lambda r:5*r*r,'U*r full-row products paired with subtractions','2h_j and h_j','<=3h_j; output <=3h_j')]:
 put(i,n,'REPLACE_OR_RECONCILE',sm(fn),local,'h_0=a; h_(j+1)=4h_j+1; '+width,raw,DOM+'; Q173 rankcost(n,r,h) L232-239 (NOT Q160 comp_gj alone)','Delta_dom7_rank: replacement contract; old arithmetic slots dominate under same width+Phi; no automatic additive delta; separate Fraction allocation slots/control')
put(207,'dom_check_Ax_to_check_u','EDGE',AC,'1 per check_Ax; gcd True for chain_zr and reduce12.out, False certify','w','callee-specific',DOM,'0 edge; count once in check_u')
put(223,'dom_rank_edge','EDGE',AC,'1 after shape, type, gcd and Ax checks; normal full rank','6xr; a','callee-specific',DOM,'0 edge; six arithmetic sites under rank contract')
put(240,'W6_high_adapter','EDGE',H,'1 per high centre; calls 47','V raw then S2 normalized','callee-specific',W6,'0 edge; 240+86=47 on success')
for i,n,c,local in [(255,'UMN_pair_rank_guard',5,'first nonzero row and rank>=3 -> first 5 pairs sufficient (C2)'),(256,'UMN_plane_rank_guard',6,'list of 6 rows; no short-circuit'),(290,'UMN_nonparallel_guard',6,'assert all, at most 6; FP-order OPEN')]:
 put(i,n,'RESERVE',mul(H,c),local,'rank result <=3 -> 2 bits','2 bits',PRE+'; rankcost calls already priced; 100*A(V) generic guards','candidate '+str(c*3)+' per centre; reserve reconciliation, not proven net addition')
put(291,'UMN_single_kernel','COMPONENT',H,'1 high centre; r=3..5, alpha<=2L_r','s<=a+1, z=s+ceil_log2(r); U/AU/q separate','<=5z+3+ceil_log2(r) candidate',PRE+'; Q173 CP04 k2cost L244-247; Q173 CP02 variable_height.tsv','k2cost already covers IE integer updates/assertion; no second charge; check exact count contract')
put(306,'UMN_to_W6','EDGE',H,'1 high centre after tau<=6(r-2)','|v|<=L_r(r-1)18^(r-2)M1(2L_r)','component widths',W6+'; '+PRE,'0 edge; use old or verified V cap, no tightness assumed')
put(319,'relation_basis5','RECONCILE',(1,0,0,0,0),'rank5 only; g1:26-32: kernel, LLL, is_lll, 4 dots, rank and gram_dets','x width k; alpha<=5*2^k; IE/LLL heights','Q144 LLL and G6 transient conditional',REL+'; Q160 comp_lll L125-141 (gso_calls slack includes gram_dets/is_lll)','source now present; arithmetic component already exists; audit assertion and GSO slots before any net delta')
put(321,'relation_basis3_4','RECONCILE',(2,2,1,0,0),'rank4/3 only; zrd4:72-81 kernel+LLL or LN; rank/assert dots','x width k; IE/LLL/LN heights','Q144 / G6 conditional',REL,'component exists; residual actual assertion/control binding')
put(327,'ZR_ok','COMPONENT',H123,'1 only ZR hit, nested in 334 strict wrapper','certificate q_Z <= bitlen(2 D0 X^2) conditional; u w','a*u <=q_Z+w; 7r <=q_Z+3',CL+'; Q173 closed(n,h,wb,repeat=4)','no R7 q_accept reuse; body one closed check; 334 strict separately; no extra edge charge')
put(328,'ZR_DOM_entry','EDGE',H123,'1 chain_zr entry, not per layer','6xr0; need_gcd True','callee-specific',DOM,'0 edge; domain_contract')
put(330,'UMN_high_edge','EDGE',H,'1 per visited r>=3','a','callee-specific',PRE+'; '+W6,'0 edge')
put(331,'relation_edge','EDGE',H,'1 per visited r>=3','k','callee-specific',REL,'0 edge; 319/321 mutually exclusive')
put(332,'ZR_readout','RECONCILE',H,'1 per visited rank; J<=r; <=2^(r-1) cosets, <=r^2+1 candidates each','Q160 comp_zr betas; input x,theta,D0,R; source conditional','continuous GJ and candidate transient still OPEN',ZR+'; Q160 comp_zr L161-183; chain6:162-194','aggregate old cost exists; count incl full row updates, best vector, ext_unit only hit; no complete width proof')
put(334,'ZR_strict','COMPONENT',H123,'1 only ZR hit; includes 327 then extra strict six-speed guard','q_Z,w; D0 and X','q_Z+w+3',CL,'count strict-only extra; 327 not charged twice; shared final dispatch separate')
for i,n,ct,loc in [(335,'diag_fire',H123,'1 per ZR hit (<=1/dispatch)'),(340,'diag_fail',H,'1 per failure')]:put(i,n,'DIAG',ct,loc,'p=bitlen(3N_proc+1)','p+1','Q194 diagnostic residual','A(p) each; fire/fail buckets separate')
put(339,'ZR_failure_bound','RECONCILE',H,'one per failed rank; rank5 3, rank4 4, rank3 2 Fraction arithmetic + compare; n2 r mul+r add incl zero','q=n2(b1) width <=2b1_bits+ceil_log2(r); rho denominator 42L','beta=2rho_bits+q_bits+10; raw<=2beta+1',C3+'; '+CL+'; Q160 comp_c3 fail=6Phi','r4 count corrected 3->4; existing 6Phi allowance count covers arithmetic/compare but width must bind; float(v)**0.5 runtime')
put(345,'C3_kernel','RECONCILE',H,'1 on failure; r=3..5, alpha<=r*C_r*L_r; T<=2bitlen(alpha)','IE U/AU/q with guard C=336,182,42','CP02 variable_height/recurrence candidate',C3+'; Q160 comp_int_kernel_1row; CP02 family_height_layers.tsv','existing C3 aggregate; use source-specific integer kernel replacement if old width/count insufficient; no double charge')
put(350,'C3_solve','RECONCILE',H,'1 per failure after A*Bm; 6x(r-1) augmented r cols','s=max(a_next,w); x_next via Cramer','h_j=4h_(j-1)+1, final division 2h',''+C3+'; Q160 comp_c3 solve; chain6:34-49','existing C3 solve but final constructors/pivot/check controls not fully bound; replacement rankcost contract')
put(354,'C3_rank','RECONCILE',H,'1 per successful descent after gcd/nonzero guards; 6x(r-1)','a_next; h_j=4h_(j-1)+1','4^(r-1)*a_next+(4^(r-1)-1)/3',C3+'; Q160 comp_c3 rank; m2_first:82-96','existing C3 rank aggregate, full-row slot comparison; no automatic extra')
put(360,'ZR_to_rank2','EDGE',H123,'once iff all high layers fail','a_rank2,k','callee-specific',DOM+'; '+W6,'0 edge; no endpoint on early hit')
put(400,'reduce12_check_u','EDGE',D5,'1 dim5; gcd True','w','callee-specific',DOM,'0 edge; domain contract')
put(407,'reduce12_basis','COMPONENT',D5,'1 dim5; <=295240 greedy tests; before deletion','5-bit integer, <=6x6','beta 21845; raw<=2beta+1',BR+'; CP02 rank_basis_cost LH','existing 1 greedy basis per dim5; sort/key OPEN')
put(410,'reduce12_rank_four','NEW',D5,'1 rank(four)==4 guard after fixed deletion, shape 4x6','5-bit integer, <=4 pivots','h4=4^4*5+85=1365; raw<=2h4+1',BR+' (greedy only; no explicit independent rank(four) call in route count)','Delta_rank_four candidate independent cost; do not assume slack in greedy scan')
put(412,'reduce12_kernel','COMPONENT',D5,'1 dim5, 4x6 kernel R=4','alpha<=58; U bits1053, AU1059','per-row CP02 kernel_recurrence',TOP+'; Q173 CP02 kernel_recurrence 7.5.LH','already charged once; not a new call')
put(413,'reduce12_hnf','COMPONENT',D5,'1 dim5; one two-row Euclid phase plus upper reduction','raw kernel 1053; passes <=2106; stored 3792','all operand/temp 7586; output20',TOP+'; Q173 CP02 hnf_height_cost.tsv 7.5.LH','existing exact HNF envelope candidate; C3 not new arithmetic')
for i,n in [(425,'reduce12_s_den'),(426,'reduce12_p_den')]:put(i,n,'RESERVE',D5,'1 each after first nonzero 2x2 minor; 426 short-circuit; success den=1','1 bit on successful path; failing den<=2a+1','<=2a+1',SOL+'; CP02 entry_cost 2x2 coordinate readout; broad generic solve','2 each success; control slot candidate, not automatic net addition')
for i,n in [(427,'reduce12_s_int'),(428,'reduce12_p_int')]:put(i,n,'RESERVE',D5,'1 each after denominator assertions before rank2 table/LR2 guard','k_pre<=w+21 (Cramer; a<=20), NOT table k<=26','<=k_pre',SOL+'; Q173 rankcost solve includes 4r extra slots','abstract division by 1 M(k_pre,1); runtime conversion; verify reserved solve slot before adding')
put(433,'reduce12_check_Ax','EDGE',D5,'1 dim5 after coordinate reconstruction; gcd True','a<=20; k_pre<=w+21','callee-specific',DOM,'0 edge')
put(434,'reduce12_key_L','COMPONENT',D5,'1 dim5 despite key unused: 15 det 4x4, 15 gcd, 15 div; signnorm','input 5 bits; minors<=954^2; pivot det accumulator <=5460 cap','CP02 entry_cost key_L; CP04 uses 6000 Phi reserve',KEY+'; CP02 entry_cost key_L','already explicitly charged; do not add again; containers OPEN')
put(435,'rank2_DOM','EDGE',E,'1 per rank2 certify; need_gcd=False for u only; x gcd still','a,k_pre,w','callee-specific',DOM,'0 edge')
put(436,'rank2_UMN','COMPONENT',E,'1 rank2 certify; 6 halfplane/atan2, <=5 line dedup, 6 det, gcd, 2 div, 6 dots','a; normal vector <=a+1 bits, v<=2a+2','det <=2a+3; products <=2a+2',UM,'existing integer polynomial; float order/sort runtime OPEN (umn L14)')
put(437,'rank2_W6','EDGE',E,'1 rank2 centre; 86->47','v <=2a+2 bits','callee-specific',W6,'0 edge; no double W6')
assert set(D)==set(seats),(set(seats)-set(D),set(D)-set(seats))
# link every row to the independent exact source and previous ledger, preserve seat proposal.
out=[]
for i in sorted(seats):
 r=B[i]; n,action,ct,local,width,raw,slot,delta=D[i]; rep=reply.get(i,{}); prop=rep.get('slot',rep.get('slot_map','Q198-A05 report section '+str([47,48,50,53,55,69,86,139].index(i)+1) if i in [47,48,50,53,55,69,86,139] else ''))
 out.append((i,r['site_id'],seats[i],r['file_line'],r['source_expr'],r['caller'],r['dim_rank'],local,','.join(map(str,ct)),','.join(map(str,ct)),width,raw,n,action,slot,delta,prop,counts[r['site_id']],'TEST/conditional; runtime not signed'))
tab('increment_65','ordinal|site_id|seat|frozen_line|expression|caller|dim_rank|trigger_and_unit|max_counts_cold_dim1_to5|max_counts_hot_dim1_to5|operand_bits|raw_or_stored_width|increment_name|accounting_action|prior_slot_exact_locator|delta_or_remaining|seat_proposal|observed_CP2|status',out)
# Domain rank: prove a coarse per-pivot propagation and cost comparison, not the tight minor lemma (S3).
A=lambda w:w+1; M=lambda u,v:(u+1)*(v+1); G0=lambda w:(2*w+1)*(w+1)**2; G1=lambda w:(2*w+3)*(w+1)**2; phi=lambda w:32*w**3+116*w**2+148*w+64
lg=lambda n:(n-1).bit_length()
def hlast(a,r):return 4**r*a+(4**r-1)//3
def rank_old(n,r,a,piv=None):
 p=min(n,r) if piv is None else piv; h=hlast(a,p); slots=2*n*r+n*p+p*(n-1)*(1+2*r);return slots,h,slots*phi(h)
# S1 only uses earlier Q173 heights for pre-threshold (Q193 e is table-only).
heights={(int(r['dim_L']),int(r['r'])):r for r in ref('PT019-Q173-GPT-C-CP02/family_height_layers.tsv') if r['N']=='7'}
rankrows=[]; dr=[]; family=[]
for d,ranks in enumerate(Rs,1):
 for j,r in enumerate(ranks,1):
  hrow=heights[d,r]; a=int(hrow['A_bits']); xoff=int(hrow['x_bits_offset_from_b']); oldn,beta,oldcost=rank_old(6,r,a)
  # All full-rank search/filter/construction slots at uniform beta. At most 6r search even on deficient inputs.
  cnt=6*r+6*r+5*r+5*r*(1+2*r); assert cnt<=oldn
  h=a; stepcost=6*r*phi(a)
  for p in range(r):
   hp=4*h+1; search=6-p; flt=5; u=5
   # phi called at max reduced operands for each Fraction operation; raw itself separately recorded
   pc=(search+flt+u)*phi(h)+u*r*phi(2*h)+u*r*phi(3*h)
   stepcost+=pc
   rankrows.append((d,j,r,p+1,a,h,2*h,3*h,hp,search,flt,u,u*r,u*r,pc,'full rank path; per-pivot row updates independent'))
   h=hp
  assert h==beta and stepcost<=cnt*phi(beta)<=oldcost
  controls=6*r*A(3)+r*A(3) # i!=r + r+=1; identities/container separately
  alloc=6*r+5*r*(1+2*r)
  dr.append((d,j,r,a,xoff,beta,oldn,cnt,alloc,stepcost,oldcost,oldcost-stepcost,controls,'conditional; old rankcost dominates arithmetic; allocation slots/runtime distinct; control reserve reconcile'))
 # actual per-dispatch max by rank2 success branch; rank2 may not be visited in d1..3
 slots=sm(lambda r:6*r+5*r*(1+2*r))[d-1]
 total_old=sum(x[10] for x in dr if x[0]==d); total_new=sum(x[9] for x in dr if x[0]==d)
 family.append((d,UC[d-1],GC[d-1],AC[d-1],sum(ranks),6*GC[d-1],sum(ranks),6*sum(ranks),6*sum(ranks),6*(sum(ranks)-len(ranks)),slots,total_old,total_new,0,'rank2 conditional on all high failures; domain rank arithmetic replacement only'))
tab('dom7_rank_pivot','dim|rank_call|r|pivot|input_a|stored_before|factor_bits|product_bits|stored_after_and_raw_sub|search_cmp|filter_cmp|div|mul|sub|cost_per_pivot|scope',rankrows)
tab('dom7_rank_contract','dim|rank_call|r|a|x_offset_from_w|beta|old_slots|new_uniform_slots|fraction_object_results_cap|new_per_pivot_arithmetic_cost|old_uniform_arithmetic_cost|slack_numeric|index_and_increment_cost|status',dr)
tab('domain_family_counts','dim|check_u|check_u_gcd_true|check_Ax|sum_r|gcd_u|gcd_x|dot_mul|dot_add_incl_zero|dot_add_nontrivial|fraction_objects_cap|rank_old_cost|rank_refined_cost|extra_rank_arith_if_old_retained|scope',family)
# Reconcile Qwen observed counts directly from exact raw per-site observations.
by=lambda i:counts[B[i]['site_id']] if i in B else counts[G[i]['site_id']]
assert by(185)==642 and by(190)==297 and by(191)==by(192)==774
assert by(186)==145 and by(189)==535 and by(184)==62 and by(207)==38
assert by(204)==258 and by(216)==107 and by(221)==642 and by(188)==642
sumr=by(185)//6; n_ax=by(223); n_u=by(184); n_g=by(204)//6
assert by(189)==5*sumr and n_ax==38 and n_g==43
obs=[('rank explicit Fraction constructors',by(185),'site185','observed, not bound'),('rank division results',by(190),'site190','observed'),('rank product results',by(192),'site192','observed'),('rank subtraction results',by(191),'site191','observed'),('arithmetic Fraction results',by(190)+by(191)+by(192),'190+191+192','not internal Python allocations'),('explicit+arithmetic Fraction results',by(185)+by(190)+by(191)+by(192),'185+190+191+192','2487 logical result slots; not Phi cost by itself'),('check_u gcd',by(204),'A204 / dom7:38','existing A station; not new site'),('check_Ax gcd',by(216),'A216 / dom7:48','existing A station'),('check_Ax multiplication',by(221),'A221 / dom7:50','existing A station'),('check_Ax nontrivial additions',6*(sumr-n_ax),'A220 / dom7:50','derived; sum starts from 0; safe 6*sumr includes zero add'),('check_Ax additions incl initial zero',6*sumr,'A220 / dom7:50','abstract safe count for frozen 38 calls'),('rank index compare',by(188),'A188 / dom7:25','existing A station'),('rank pivot increment',by(193),'A193 / dom7:27','existing A station'),('dispatch minsafe products',sum(counts[s] for s,r in S.items() if r['file_line']=='dispatch7.py:28' and r['source_expr']=='a * v'),'two distinct AST sites','22*6*2; Q194 closure_primitives already 12/dispatch'),('dispatch minsafe mod',sum(counts[s] for s,r in S.items() if r['file_line']=='dispatch7.py:28' and r['source_expr']=='a * v % D'),'two distinct AST sites','22*6*2')]
assert obs[-1][1]==obs[-2][1]==264
tab('observed_reconciliation','item|count|source|scope',obs)
# Primitive delta/replacement ledger, with costs kept apart from already counted groups.
# g7.rank(four): 4 pivots,6 cols, <=3 other rows, constructors and tests as in rslot.
ns,hb,cv=rank_old(4,6,5,4); assert ns==220 and hb==1365
# actually rslot = 48+16+4*3*13=220
# rank compare result<=4 (3 bits); include one extra guard. runtime allocation excluded.
new410=cv+A(3)
# fixed E7, all not-(d) and lifts counts + exact rational THR constants
P=F(355,113*7); s=P-P**3/6+P**5/120; thr=(s*s)**4*256**5; ci=max(comb(8,j) for j in range(9)); mu=9**5*ci**5
assert max(thr.numerator.bit_length(),thr.denominator.bit_length(),mu.bit_length())<=500
Nlift=5*(9**5-1); prefix=sum(9**j for j in (1,2,1,2,3)); assert prefix==909 and Nlift==295240
fixed=[('g7.entry/SR.fold','15 pairs, <=5 folded inputs; repeated modulo','d add 15, mod150, sub75, min75, zero75','w+1','Q173 CP04 entry_boxes 7.0a'),('SR.has_relation','max partition 2+3; prefix generated at every layer',str(15*prefix)+' each product/add/mod; <=1215 final crossmod','w+5','entry_boxes 7.0a prefixmul/add/mod, crossneg/mod; hash runtime'),('g7.d_fails_all','15*9^5='+str(15*9**5),'5 products+5 adds+1 mod+1 comparison per visit; 5 CI multiplies+1 mu add per hit','w+5; CI<=7 bits; mu <= '+str(mu.bit_length())+' bits; THR numerator/denominator '+str(thr.numerator.bit_length())+'/'+str(thr.denominator.bit_length())+' bits','entry_boxes 7.0b; 429-bit observed cannot attribute exact internal primitive from aggregate alone'),('g7.lifts','5*(9^5-1)='+str(Nlift),'5 products+5 adds+1 mod; accepted: 1 div, negation, subtraction, 6 products+6 adds, zero/in_V guard','partial dot w+5; h<=5; check w+8','CP02 entry_cost; CP04 lifts and integer checks; 2 visits dim4'),('g7.rank full','<=295240 x 6, <=6 pivots','rslot count '+str(rank_old(Nlift,6,5)[0]),'beta 21845','CP02 rank_basis_cost full lift rank; 2 calls dim4'),('g7.basis_rows','<=295240 trials, <=6x6; no integer modification of selected row','rslot '+str(rank_old(6,6,5)[0])+' per trial','beta 21845','CP02 rank_basis_cost greedy; sorting runtime'),('g7.int_kernel','R<=3 at dispatch L40; R=4 at reduce12/dispatch dim4','per row T=2*bitlen(alpha*U_prev), div<=T(m-j), updates<=div*(m+R)','alpha<=58; IE exact U,AU,q,raw','CP02 kernel_recurrence + top_heights'),('chain6.solve','6xr, augmented r+1, no normalization, all rows/full columns','6(r+1) ctor; <=6r pivot cmp; <=5r div+5r(r+1) mul/sub each; r final div, denominator cmp, int conversion; 6r dot mul/add','h_j=4h_(j-1)+1; final division 2h_r; x via Cramer','Q173 CP04 rankcost solve; C3 separate replacement; no automatic merge with Q160 GJ')]
tab('callee_binding','callee|entry_or_count|primitive_contract|width|slot_or_gap',fixed)
# independent IE and HNF table checks
ie=[]; u=1
for j in range(1,5):
 v=58*u; t=v.bit_length(); un=2*v*3**t*u; m=6; div=2*t*(m-j); update=div*(m+j) # actual krows depends total R; record symbolic separate
 ie.append((j,58,t,2*t,un.bit_length(),(58*un).bit_length(),(v+1).bit_length(),div,'updates <= div*(6+R); not div*(6+j) unless j=R'));u=un
assert [x[4] for x in ie]==[17,77,289,1053] and [x[5] for x in ie]==[23,82,295,1059]
tab('ie_recheck','row|alpha|active_cap_bits|passes|U_bits|AU_bits|quotient_bits|max_div_per_row|update_scope',ie)
# Exact per-family proposed increments, not a new total P7. Use prior broad reserve where mapped.
# w=bitlen(max u), g6 model G0 inherited Q173; G1 Q166 alternative separate.
inc=[]
for d in range(1,6):
 high=H[d-1]; cc=51*high; c410=new410 if d==5 else 0
 inc.extend([(d,'Delta_rank_four',410,str(D5[d-1]),'beta=1365; rank slots=220; guard width3',str(c410),'NEW candidate; old greedy rank does not explicitly include separate check; add once if A00 accepts'),(d,'Delta_UMN_rank_guards','255,256,290',str(17*high),'A(2)=3',str(cc),'RESERVE; existing 100*A(V) may cover; no net debit before reconcile'),(d,'Delta_dom7_rank','185,186,189,190,191,192,188,193',str(AC[d-1]),'see dom7_rank_contract','0 arithmetic extra under Q173 same-scope contract','REPLACEMENT; index/control and allocation separate'),(d,'Fraction_object_slots','185+190+191+192',str(family[d-1][10]),'logical ctor/result count','runtime F_alloc(beta) parameter','not 2487 extra Phi calls; arithmetic result allocation not extra arithmetic'),(d,'Delta_reduce12_den_int','425-428',str(4*D5[d-1]),'w+21 Cramer before threshold','4+4*(w+22)' if d==5 else '0','RESERVE: denominator compare 2 each; int divide by1 M(w+21,1); old solve reserve'),(d,'Delta_dom7_check_u_and_Ax','151,207 plus A204,216,220,221',str(UC[d-1])+' check_u; '+str(AC[d-1])+' Ax','u w, x k, A a','see domain_family_counts and domain_contract.tsv','existing Q173 domcost includes gcd and dots; same model counts, retain A owner for S2'),(d,'Delta_LR2_inverse',139,'<=1','k_pre, H=4(k_pre+1)+16','0 extra in abstract model; invcost(k_pre+1) existing','actual pow implementation OPEN; LR2 only'),(d,'Delta_diag','48,50,53,55,69,184,335,340','per-site count in increment_65','p=bitlen(4N_proc+1), V_hist','sum site counts * A(width)','OPEN process/runtime'),(d,'Delta_G6_callee','319,321,332,339,345,350,354','per-site count in increment_65','source-specific width conditional','symbolic replacement minus old allocated slot, nonnegative part only','OPEN continuous temporary/slot/entry validation, no fabricated net delta')])
tab('increment_summary','dim|increment|stations|calls_or_slots|width|cost_candidate|accounting_decision',inc)
# Additional A-site cross-links requested by card, not the entire S2 review.
tab('domain_contract','source|site_ordinal|count_per_call|width|cost|old_slot|scope',[
('dom7:34-35','199,201,202','6 positive + 5 order; 5 index additions','w, index<=3','11A(w)+5A(3)',DOM,'check_u, arithmetic only'),('dom7:38-39','204,205','6 gcd+1 comparison iff need_gcd','w','6G(w)+A(w)',DOM,'G0 Q173; G1 Qwen separate; no duplicate'),('dom7:48-49','216,217','r gcd +1 compare','k','rG(k)+A(k)',DOM,'all check_Ax including need_gcd=False for u'),('dom7:50','219,220,221','6r products; <=6r adds incl zero; 6 list element compares','a,k; accumulated <=a+k+ceil_log2(r)','6r[M(a,k)+A(a+k+ceil_log2(r)+1)]+6A(max(w,a+k+ceil_log2(r)+1))',DOM,'Q173 dots already counts 6r; list runtime separate'),('dom7:25,27','188,193','6r index compares+r increments','3','7r*A(3)',DOM,'100*A(a+k+w+10) per domcost reserve; actual control allocation not certified'),('dispatch7:28,56-57','183 (edge), separate AST sites','12 mul +12 mod+6 sub+6 inner min+5 outer min+1 multiply7+1 eq','R7 q_accept only on R7; ZR/LR2 own certificate widths','Q194 closure_primitives 12/12; no new R7 debit','Q194 S3 closure_primitives.tsv source dispatch7:28,56-57','shared only; other exit widths separately'),('d4cl7:23 / g2cl7:91','327/334','one ok: 18 mul+12 mod+6 sub+6 min+8 cmp; strict extra 18 mul+12 mod+6 sub+6 min+6 cmp','q_Z+w+3 (ZR) or own endpoint','old closed n*(5M+5A)+4A with 4 repeats at ZR; same-domain widths conditional',CL,'no repeated charge 327 nested in 334')])
# Old Q177 CP02 dedup count check (already signed four sites, keep separate).
p177=ref('PT019-Q177-GPT-C-CP02/primitive_cost.tsv'); dedup=q('q188/q188_cp02_dedup_map.tsv')
for r in dedup:
 m=[x for x in p177 if x['model']==r['model'] and x['unit']==r['unit'] and 'dedup' in x['primitive'] and '60,62' in x['locator']]
 assert len(m)==1 and int(m[0]['count'])==int(r['cp02_count']) and int(r['cp02_count'])>=int(r['need_2(n+2)']),r
# Preserve concrete discrepancy list, not silently correct seats.
diff=[('A05 first observed transcription','48','5','50','CP2 counts sum, Hesper ERRATA-A05-1; all 65 match b69'),('A05 observed','53,55,69','6,12,5','50,50,19','no influence on bound'),('A05 call per process','47','<=number of CL7 chain entries','<=4*number of normal dispatch (plus separately scoped CLI)','high+rank2; 47=240+86 on CP2 data 50=31+19'),('A02 new guard count','255','<=5 per high centre','<=5, 15 max/dispatch d1; cost45','C2 nonzero first row and rank>=3; pre7 rankcost already prices callee; 100A guard reserve'),('A02 failure_bound','339','<=3 Fraction operations','r4=4; r5=3; r3=2 + compare','g2cl7:85-88; old 6Phi count allowance; widths conditional'),('A02 reduce12 int width','427,428','k<=26','k_pre<=w+21 before R7 threshold','Q193 table k bound not applied to LR2 / earlier code; CP02 Cramer'),('A02 key_L and HNF','413,434','new aggregate','already explicit Q173 CP02/CP04 rows','avoid duplicate; old candidate not proof'),('A02 relation_basis5','319','source absent','g1:26-32 source present, hash matched','count boundary now locatable; inherited arithmetic/G6 still conditional'),('A10 rank shape','185-192','no Q160 GJ, new full rank cost','Q173 rankcost explicitly same full-row nonnormalized recurrence','replacement vs new addition; Q160 comp_gj itself states no scaling; actual G6 not signed'),('A10 Fraction objects','185,190-192','642 explicit+1845 generated','2487 confirmed','counts logical results not extra Phi charges; runtime allocation parameter'),('A10 gcd model','all','G(w)=(2w+3)(w+1)^2','Q173 G0=(2w+1)(w+1)^2','keep model variants distinct; G1-G0=2(w+1)^2; no silent subtraction'),('A10 uncovered gcd/dot/index','204,216,220,221,188','new missing station','all already A category in Q194','link, S2 review later; no new site count'),('A10 dot additions','220','414','414 nontrivial; safe 642 incl initial 0','same count unit as Q173 dots, not observation of C implementation'),('A10 duplicate minsafe','dispatch7:28','2 mul/mod per speed','confirmed 264/264 observed; Q194 12/12 per read','R7 no new debit; other endpoints own widths'),('Q199 freeze manifest','frozen_q058','all OK','10 present verified; 8 listed upstream members absent','subset, not failure of present bytes; tfn_sr copied from prior CP2 pin')]
assert by(47)==by(240)+by(86) and by(69)==by(86)
tab('first_differences','item|site|prior|recomputed|disposition',diff)
tab('q197_control_recheck','model|unit|old_count|needed|status',[(x['model'],x['unit'],x['cp02_count'],x['need_2(n+2)'],'MATCH; Q197 already signed') for x in dedup])
tab('remaining_open','item|source|needed|scope',[( 'G6 continuous callee widths','319,321,332,339,345,350,354','actual per-operation stored/raw, inherited BC/LLL/ZR and C3 width bindings','S2/S3; component prices not proof'),('dom7.rank tight width','185-192','5a+7 minor lemma / Q200; S1 uses broad 4h+1','S3 not started'),('runtime Fraction slots','185+190-192','F_alloc and internal C implementation, mixed operands','logical result slots only'),('FP order','g2cl7:61; umn:14','exact angular order / T6 frozen replacement','successful route only'),('runtime/cache/log','cl7bind; dispatch; all counters','process cap, historical MAXIN, allocation/hash/sort/log, pow C','not zero; separate'),('unresolved A stations','204,216,220,221,188 etc','full 268 review under S2','only requested cross-links here'),('S1 signed four control sites','374,377,378,387','already Q197, no S1 recharge','cold 24T+22+3; warm 3'),('full chain','CL7 dispatch','fresh natural replay and runtime domain','0 new dynamic chain replays')])
summary=Counter(x[1] for x in D.values()); assert sum(summary.values())==65
print('65 stations; 4 Q197; observed counts 69/69; classification',dict(sorted(summary.items())),'; refs',len(verification),'new410',new410)
tab('summary','item|value', [('stations',65),('B69',69),('Q197_excluded',4),('observed_counts_match',69),('source_spans_match',69),('prior_manifest_member_count',len(rows((IN/'reference_provenance.tsv').read_text()))),('fraction_explicit',642),('fraction_arithmetic_results',1845),('fraction_total_results',2487),('new_rank_four_candidate',new410),('new_chain_replays',0)]+sorted(summary.items()))
