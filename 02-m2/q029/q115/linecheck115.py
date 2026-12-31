"""Q115 (Hesper): mechanical check that every file:line cited in the Q115 path table holds the cited token, and that each
cited file has the cited SHA-256. Read-only. Prints one line per citation; exit code 1 on any mismatch."""
import hashlib, sys
Q109='/workspace/work/pt019/q109/run'; F58='/workspace/work/pt019/q029/q099/frozen/q058'; F52=Q109+'/frozen/q052'
CC='/tmp/pt019a/02-m2/q029/q111/cl7chain'; A49=Q109+'/ext/a49v2'; C45=Q109+'/ext/c45/reader'
F5=Q109+'/ext/f5int/PT008-TFN-F5-INT-v1.0/F5INT'
FILES={'chain6_v6':(Q109+'/chain6_v6.py','522794c91adcc124000bf704a5c71c872bbae99c9a6915b040bd538e1555aa0e'),
 'm2_first':(F52+'/m2_first.py','ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39'),
 'zrd4':(F52+'/zrd4.py','175ab6d45257922590160a70de06611383521a2e751257f644c62843d40b3011'),
 'chain6':(F52+'/chain6.py','53a9bfe5f5f84002ddd18441003223fac82f84d6566487e05f00cbe675cf5c53'),
 'cl7load':(Q109+'/cl7/cl7load.py','7272416bc0803fcafe5806f757817b9d84b4513d3858443b2739d9b4261ef4b0'),
 'f5int':(F5+'/f5int.py','8ac56bce72e1151779df728d997fd1f52f35d5ad4627ba0949db459ed1a2f186'),
 'selector':(A49+'/selector.py','43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad'),
 'poly45v2':(A49+'/poly45.py','a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e'),
 'g2cl7':(CC+'/g2cl7.py','3bc20bcb080b5d3c8472efdd630a6c1fab2dc75a60a15da26b33ea7d967f2c9c'),
 'threefcl7':(CC+'/threefcl7.py','e3bded5fc09530957b6cd290b73ce99ae91d3453414bb436d01cb38f17e2bb42'),
 'd4cl7':(CC+'/d4cl7.py','efeb979aeeadf07dec3997ea6039b2c1eb5acc3b7dc624d453ee4ec18ca5a9b9'),
 'cl7bind':(CC+'/cl7bind.py','d0d86517118ffd5e22557ae248a949c8d522725f5de0c44d8c5f2fe727f5a822'),
 'g7':(F58+'/g7.py','da32a0a335ac85c0a1edcb359d5aa8f790ea88025c9e4086da124216fd2730fa'),
 'g1':(F58+'/g1.py','e6ade9a2fe7009ccfb70054376abde31dbfc1444083295915b824ebe49340b17'),
 'zrd4_58':(F58+'/zrd4.py','175ab6d45257922590160a70de06611383521a2e751257f644c62843d40b3011'),
 'chain6_58':(F58+'/chain6.py','53a9bfe5f5f84002ddd18441003223fac82f84d6566487e05f00cbe675cf5c53'),
 't7':(C45+'/t7.py','da69f1048267c0ef599d2507e74465b9a84372d579a20ad78b9e2974dbc28f46'),
 'q41_layers':(C45+'/q41_layers.py','733b8e0f610e89d68df0113776cf08d6abbc1731907b28b56d5697c539bbdaef'),
 'q4':(C45+'/q4.py','e67b0aa45dd821503c2cc43fdc57feea1d7fb597784dd819272936f6c02db278'),
 'rank3':(C45+'/rank3.py','f5667b0677f44103835ca7683a254bc7367949653a0e6bf3c0a7f8be63d40997'),
 'selector7':(C45+'/selector7.py','34586891d2dbc6bff341d7b780bde4b542ec9a5559d9be4930f49630cc101040'),
 'sub':(C45+'/sub.py','4e59fbf8a5b23fc5a1e9a7bf740c6268aa669237ba2abd032f6c3841ed31b07c')}
CITE=[('chain6_v6',507,'def handle'),('chain6_v6',509,'d == 0'),('chain6_v6',513,'K1BOUND'),('chain6_v6',516,'for drop in range(4)'),
 ('chain6_v6',457,'def chain'),('chain6_v6',462,'def _chain'),('chain6_v6',236,'def umn_r'),('chain6_v6',256,'5 * (r - 2) + 1'),
 ('chain6_v6',187,'def f5_time'),('chain6_v6',204,'def f5_adapt'),('chain6_v6',284,'def relation_basis'),('chain6_v6',289,'Z.relation_basis'),
 ('chain6_v6',309,'def zr_readout'),('chain6_v6',316,'itertools.product'),('chain6_v6',391,'def fail_check'),('chain6_v6',397,'Z.failure_ok'),
 ('chain6_v6',489,'x_old'),('chain6_v6',499,'drop = '),('chain6_v6',217,'def certify2'),('chain6_v6',223,'15 * L'),('chain6_v6',227,'CL.a49_select'),
 ('chain6_v6',128,'def check6'),('chain6_v6',173,'def e0_lift'),('chain6_v6',166,'def folded_relation'),('chain6_v6',266,'def reduced_relations'),
 ('m2_first',47,'def entry'),('m2_first',72,'def d_all_fail'),('m2_first',59,'def mu'),('m2_first',102,'def lifts'),('m2_first',118,'def basis_rows'),
 ('m2_first',127,'def int_kernel'),('m2_first',135,'while True'),('m2_first',176,'def lr2sq_time'),('m2_first',197,'def ok_closed'),('m2_first',205,'def witness'),
 ('zrd4',41,'def lll'),('zrd4',46,'while k < len(B)'),('zrd4',61,'def lagrange'),('zrd4',64,'while True'),('zrd4',72,'def relation_basis'),
 ('zrd4',83,'def failure_ok'),('zrd4',136,'def chain_noscan'),('chain6',162,'def zr_readout'),('chain6',169,'itertools.product'),
 ('cl7load',334,'def _cert'),('cl7load',373,'def a49_select'),('cl7load',379,'def c45_read'),('cl7load',385,'def f5_centre'),
 ('f5int',82,'def F5int'),('f5int',14,'def v5'),('f5int',16,'while x % 5 == 0'),('f5int',24,'def alpha_step'),
 ('selector',182,'def select'),('selector',189,'while len(values)<5'),('selector',44,'def short_input'),('selector',39,'def finite_table'),
 ('selector',153,'def geometric'),('selector',122,'def low_relation'),('selector',85,'def centre_grid'),('selector',92,'product(range(d)'),
 ('selector',135,'centre_grid(W,(2,6,4,12,11,10,9,8,7,5,3))'),('selector',144,'centre_grid([p,q],(2,6,4,12,11,10,9,8,7,5,3))'),
 ('selector',146,'centre_grid([p,q],range(13,25))'),('selector',106,'def plane_time'),('selector',109,'rule(p,q'),('selector',150,'plane-low'),
 ('selector',179,'plane-middle'),('selector',175,'middle-babai'),('selector',160,'rank4'),('selector',167,'rank3-Z14'),
 ('poly45v2',6,'def egcd'),('poly45v2',8,'while b'),('poly45v2',27,'def polygons'),('poly45v2',42,'def rule'),
 ('g7',33,'def entry'),('g7',40,'def d_fails_all'),('g7',53,'def lifts'),('g7',77,'def basis_rows'),('g7',83,'def int_kernel'),('g7',87,'while True'),
 ('g7',26,'BOX = '),('g7',107,'def hnf2'),
 ('g2cl7',118,'def mode_chain'),('g2cl7',120,'for target in (3, 2, 1)'),('g2cl7',90,'def chain_zr'),('g2cl7',92,'while r >= 3'),('g2cl7',47,'def umn_r7'),
 ('g2cl7',66,'ROWS * (r - 2) + 1'),('g2cl7',30,'def w6'),('g2cl7',37,'while len(S2) < 5'),('g2cl7',41,'CLB.a49_w6'),('g2cl7',77,'def rel_basis'),
 ('g2cl7',94,'C6.zr_readout'),('g2cl7',80,'def fail_bound'),('g2cl7',106,'M.int_kernel([b1], r)'),('g2cl7',113,'threef.certify'),('g2cl7',87,'def accept_strict'),
 ('g2cl7',166,'def mode_edge'),
 ('threefcl7',31,'def certify'),('threefcl7',32,'CLB.w6_time'),('threefcl7',35,'21 * L'),('threefcl7',36,'d4.lr2sq'),('threefcl7',38,'d4.witness'),
 ('threefcl7',42,'def check'),('threefcl7',46,'r == 5'),('threefcl7',48,'for drop in range(5)'),('threefcl7',18,'def reduce12'),
 ('d4cl7',18,'def ok'),('d4cl7',19,'def witness'),('d4cl7',20,'for i in range(6)'),('d4cl7',23,'for a in range(1, D)'),('d4cl7',25,'CLB.c45_fallback'),('d4cl7',27,'def lr2sq'),
 ('cl7bind',61,'def a49_w6'),('cl7bind',72,'def w6_time'),('cl7bind',83,'while len(S2) < 5'),('cl7bind',95,'def c45_fallback'),
 ('g1',26,'def relation_basis5'),('zrd4_58',41,'def lll'),('zrd4_58',61,'def lagrange'),('zrd4_58',64,'while True'),('zrd4_58',72,'def relation_basis'),
 ('chain6_58',162,'def zr_readout'),('chain6_58',169,'itertools.product'),
 ('t7',73,'def read'),('t7',80,'EQUAL_SPACING'),('t7',83,'certified_anchors'),('t7',37,'def certified_anchors'),('t7',27,'def grid_time'),('t7',89,'to_rank3'),
 ('q41_layers',24,'def to_rank3'),('q41_layers',39,'def layered'),('q41_layers',88,'def centre_layer'),
 ('q4',8,'def complete_basis'),('q4',11,'while sum(1 for t in y if t) > 1'),('q4',40,'def lll_pairs'),('q4',43,'while k < len(P)'),
 ('rank3',29,'def lll'),('rank3',31,'while k<len(B)'),('rank3',13,'while sum'),('selector7',63,'def small_runner_time'),('selector7',77,'def safe_center'),
 ('sub',54,'def col_hnf'),('sub',64,'while True')]
bad=0
for k,(p,h) in FILES.items():
    got=hashlib.sha256(open(p,'rb').read()).hexdigest(); ok=got==h; bad+=not ok
    print('SHA\t%s\t%s\t%s'%(k,'OK' if ok else 'MISMATCH '+got,p))
src={k:open(p).read().split('\n') for k,(p,h) in FILES.items()}
for k,ln,tok in CITE:
    line=src[k][ln-1]; ok=tok in line; bad+=not ok
    print('LINE\t%s:%d\t%s\t%r'%(k,ln,'OK' if ok else 'MISMATCH',line.strip()[:110]))
print('TOTAL files=%d cites=%d mismatches=%d'%(len(FILES),len(CITE),bad)); sys.exit(1 if bad else 0)
