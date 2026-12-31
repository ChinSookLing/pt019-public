# A03: compare own §3 type sets (hv_b rule) with the literal lists in author CubeD.lean (text parse only)
import re
src=open('a00/PT019-KEY-13-A00/lean/CubeD.lean').read()
L={n:[int(x) for x in re.search(r'def %s : List Nat := \[([^\]]*)\]'%n,src).group(1).split(',')] for n in ('odds','others')}
def pattern(q,r):
    m=0
    for k in range(1,6):
        for j in range(6):
            if 1<=((k*q)//60+j*r)%6<=4: m|=1<<(6*(k-1)+j)
    return m
odd={pattern(q,r) for q in range(360) for r in (1,5)}
allt=odd|{pattern(q,r) for q in range(360) for r in (2,4)}
print('author odds',len(L['odds']),'others',len(L['others']),'odds==own odd',set(L['odds'])==odd,'others==own all',set(L['others'])==allt)
