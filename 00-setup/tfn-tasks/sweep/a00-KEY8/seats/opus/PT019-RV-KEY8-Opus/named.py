from fractions import Fraction as F
def mf(n,V,t): a,d=t.numerator,t.denominator; return min(min(a*v%d,d-a*v%d) for v in V), d, all(n*min(a*v%d,d-a*v%d)>=d for v in V)
out=[]
for n,V,t in ((6,(111,24,36,48,115),F(61,666)),(6,(12,24,36,48,6605),F(6485,7926))):
    m,d,okk=mf(n,V,t); out.append(f'§2 {V} t={t}：D3 {okk}，最小折叠余数 {m}，N·m={n*m} vs d={d}（取等 {n*m==d}）；a/11 可行 {[a for a in range(1,11) if all(n*min(a*v%11,11-a*v%11)>=11 for v in V)]}')
n=49; V=[1+97*10**4]+[i+97*i*i for i in range(2,47)]+[97*10**17,97*10**21]
t=F(3062503092780316721323,297062500000000000000000); m,d,okk=mf(n,V,t)
out.append(f'§4 49 人例：行数 {len(V)}，全部 >49 {all(v>49 for v in V)}；D3 {okk}，最小折叠余数 {m}；两外行各自封死全部 a/97 {all(any(min(a*v%97,97-a*v%97)*49<97 for v in V[-2:]) for a in range(1,97))}')
B=[(6,(1,3,4,5,9),F(1,6)),(7,(1,4,5,6,7,11),F(15,49)),(8,(1,2,3,4,5,7,12),F(1,8)),(8,(1,3,4,5,7,11,12),F(1,8)),(8,(1,3,4,5,7,11,18),F(1,8)),(8,(1,4,5,6,7,11,13),F(1,8)),(8,(2,6,7,8,10,13,14),F(3,16)),(5,(1,2,3,4),F(1,5)),(7,(2,7,10,12,13,16),F(4,35)),(7,(2,6,8,10,13,280),F(1121,1960)),(6,(1,27720,55440,271657,271703),F(3,17)),(5,(3,5,12,16),F(11,15))]
for i,(n,V,t) in enumerate(B,1):
    m,d,okk=mf(n,V,t); out.append(f'§6.2 第 {i if i<11 else (11 if i==11 else 12)} 张 t={t}：D3 {okk}，最小折叠余数 {m}')
print('\n'.join(out))
