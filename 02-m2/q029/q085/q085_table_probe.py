"""PT019-Q085 TEST probe (Hesper, A03). For every u that the Q049 TEST logs routed to the rank-2 'table' witness,
call (1) the Q049 stand-in m2_first.witness (pair denominators first, then D=2,3,...) and (2) the bound A49-T01
selector.select (43310791...). Report the stand-in's exit tag (pair(i,j) / scan), and whether the A49 denominator
happens to equal some pair sum u_i+u_j. Exact integers only; no K11, no network."""
import re, sys, os, hashlib, itertools
from fractions import Fraction as F
Q049 = '/tmp/q085x/q049'; A49 = '/tmp/q085x/a49zip'
PIN = {Q049+'/m2_first.py':'ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39',
       A49+'/selector.py':'43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad',
       A49+'/lattice.py':'da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb',
       A49+'/poly45.py':'22fa89404ad921f103ef947bcfbf586f674f4f29315d3fa41eb7f74a73f946b0',
       A49+'/finite.json':'ac9e2b951b205d02242fea7734553d05807c2f698b4ebf469a6a378f47ec9b72'}
for p,h in PIN.items():
    assert hashlib.sha256(open(p,'rb').read()).hexdigest()==h, p
sys.path.insert(0, A49); import selector as S
sys.path.insert(0, Q049); os.chdir(Q049); import m2_first as M
us=set()
for f in ('chain6.out','chain6b.out','chain6s.out'):
    for ln in open(os.path.join(Q049,f)):
        if 'table witness' in ln:
            m=re.match(r'u=([\d,]+)',ln); us.add(tuple(map(int,m.group(1).split(','))))
tags={}; pairsum=0; a49br={}
for u in sorted(us):
    a,d,tag=M.witness(list(u)); assert M.ok_closed(list(u),a,d)
    tags[tag.split('(')[0]]=tags.get(tag.split('(')[0],0)+1
    r=S.select(u); t=r.time; assert S.safe(u,t)
    a49br[r.branch]=a49br.get(r.branch,0)+1
    ps={u[i]+u[j] for i,j in itertools.combinations(range(5),2)}
    pairsum += t.denominator in ps
    print('u=%s standin=%s %d/%d | A49 %s branch=%s D_in_pair_sums=%d'%(','.join(map(str,u)),tag,a,d,t,r.branch,t.denominator in ps))
print('SUMMARY inputs=%d standin_exit=%s A49_branch=%s A49_denominator_equals_some_pair_sum=%d'%(len(us),tags,a49br,pairsum))
