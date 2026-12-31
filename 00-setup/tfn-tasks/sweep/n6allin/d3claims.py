from fractions import Fraction as F
import re
from verify_neon import ok, branches
def m(vs,t): a,d=t.numerator,t.denominator; return [6*min(a*v%d,d-a*v%d)-d for v in vs]
claims=[ # (seat, table, time, claimed margins or None)
('Qwen',(4,11,13,17,30),F(1,21),[3,39,27,3,33]),('Qwen',(1,2,3,4,5),F(1,6),[0,6,12,6,0]),('Qwen',(10,13,23,33,36),F(10,27),[21,3,51,9,27]),
('GLM',(10,13,23,33,36),F(10,27),[21,3,51,9,27]),('GLM',(4,11,13,17,30),F(1,21),[3,45,27,3,33]),('GLM',(8,11,19,27,30),F(1,23),[25,43,1,1,19]),
('GLM',(11,17,18,29,40),F(1,22),[44,8,2,20,2]),('GLM',(1,3,4,5,9),F(1,6),[0,12,6,0,12]),('GLM',(1,2,3,4,6),F(5,12),[18,0,6,12,24]),('GLM',(1,6,18,24,30),F(9,22),[32,38,26,2,14]),
('Kimi',(4,11,13,17,30),F(1,21),[3,39,27,3,33]),('Kimi',(10,13,23,33,36),F(10,27),[21,3,51,9,27]),('Kimi',(1,6,18,24,30),F(9,22),[32,38,26,2,14]),
('Kimi',(11,13,17,24,30),F(5,23),[31,1,19,7,43]),('Kimi',(8,11,19,27,30),F(1,23),[25,43,1,1,19]),('Kimi',(13,34,36,38,40),F(2,21),[9,9,33,27,3]),
('Kimi',(17,18,22,23,40),F(4,21),[9,33,3,27,27]),('Kimi',(1,2,3,4,5),F(1,6),[0,6,12,6,0]),('Kimi',(1,3,4,5,9),F(1,6),[0,12,6,0,12]),
('DeepSeek',(4,11,13,17,30),F(1,21),[3,39,27,3,33]),('DeepSeek',(1,2,3,4,5),F(1,6),[0,6,12,6,0]),('DeepSeek',(1,3,4,5,9),F(1,6),[0,12,6,0,12]),
('Neon',(1,2,3,4,5),F(1,6),[0,6,12,6,0]),('Neon',(1,3,4,5,9),F(1,6),[0,12,6,0,12]),('Neon',(10,13,23,33,36),F(1,60),[0,18,78,102,84]),
('Neon',(1,6,18,24,30),F(23,40),[62,68,44,8,20]),('Neon',(1,9,10,11,36),F(8,21),[27,33,3,3,15]),('Neon',(4,11,13,17,30),F(61,180),[204,114,258,78,0]),
('Neon',(1,11,13,24,30),F(49,144),[150,78,222,0,36]),('Neon',(6,11,17,23,40),F(49,240),[84,114,438,198,0]),('Neon',(1,5,6,7,8),F(19,36),[66,42,0,30,12]),
('Neon',(2,5,6,8,13),F(2,7),[11,11,5,5,5]),
]
out=open('D3-verdicts.md','w')
def P(s): print(s); out.write(s+'\n')
P('# N6-ALLIN exact D3 verdicts (A03, Python exact ints)')
for s,V,t,c in claims:
    mm=m(V,t); P(f'- {s} {V} t={t}: pass={all(x>=0 for x in mm)} margins={mm} claimed={c} {"MATCH" if mm==c else "MISMATCH"}')
# Neon failure table vs my branch impl; Neon hard-table claim
P('- Neon fail table (2,5,6,8,13) branches fired (A03 impl): '+str(sorted(branches((2,5,6,8,13)).keys())))
hard=[tuple(map(int,re.findall(r'\d+',l.split('t=')[0]))) for l in open('step1-report.txt') if l.startswith('   (')]
cnt={};miss=[]
for V in hard+[(1,2,3,4,5),(1,3,4,5,9)]:
    br=branches(V); g=[b for b,ts in br.items() if any(0<t%1 and ok(V,t%1) for t in ts)]
    if not g: miss.append(V)
    for b in g: cnt[b]=cnt.get(b,0)+1
P(f'- Neon 73 hard+isolated tables: closed {73-len(miss)}/73 (A03 impl), miss={miss}; branch hits (multi-count)={cnt}')
# Kimi K-U claim: t=1/d, d in 19..27, closes 20 of 71
ku=[V for V in hard if any(ok(V,F(1,d)) for d in range(19,28))]
P(f'- Kimi K-U (t=1/d, 19<=d<=27) closes {len(ku)}/71 hard tables (claimed 20)')
ku2=[V for V in hard if any(ok(V,F(1,d)) for d in range(2,28))]
P(f'  (with any d<=27 unit numerator: {len(ku2)}/71)')
