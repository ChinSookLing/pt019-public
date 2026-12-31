from gate20 import solve,safe
from cert20 import verify,dumps,loads
from fractions import Fraction as F
from pathlib import Path
import sys
if not __debug__:raise RuntimeError
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
records=[]
def demo(label,V,A,d):
    r=solve(V,A,d)
    assert verify(V,A,d,loads(dumps(r)))
    records.append([label,V,A,d,r])
    st=r['stats']
    print(label,'empty' if 'empty' in r else ('s='+str(r['s']) if r['s'].denominator.bit_length()<100 else 's bits='+str(r['s'].denominator.bit_length()))+
            ' t='+str(r['t']),'nodes,width,depth,gcd,blocks=',*[st[k] for k in ('nodes','width','depth','gcd_tests','blocks')],flush=True)
    return r

V=(12782735067,52956711763,74098394437,96015415931,118158868381,129859329600)
A=tuple((2*v+V[0])//(2*V[0]) for v in V)
assert A==(1,4,6,8,9,10)
r=demo('R19.6.2 fixed7',V,A,7)
assert r['s']==F(4,7) and r['t']==F(36,827112078667)
r=demo('R19.6.2 free',V,A,None)
assert r['s']==F(5,14)
demo('R19.6.2 fixed6',V,A,6)
demo('R19.6.2 fixed13',V,A,13)
for v in [[4,6,13],[3,5,8,13]]:
    a=[(2*x+v[0])//(2*v[0]) for x in v]
    for d in [None,len(v)+1]:
        assert 'empty' in demo('no-lift-'+str(len(v)+1)+'-'+str(d),v,a,d)
demo('d6 reduced impossible although 2/6 works',[1,2],[1,2],6)
demo('d6 same unrestricted',[1,2],[1,2],None)
demo('odd snap',[4,6,13],[1,1,3],2)
for d in [2**4096, (2**1024)*3**100*5**50*7**40*11**20*13**10*17**7]:
    r=demo('big'+str(d.bit_length()),[4,6,13],[1,1,3],d)
    assert 't' in r
demo('huge empty',[4,6,13],[1,2,3],2**1024)
demo("wrap",[1],[8],None)
for a in ([1,3,4,5],[1,3,5,5]):
    assert "empty" in demo("double miss "+str(a),[5,17,20,24],a,None)
Path('records20.json').write_text(dumps(records)+'\n')
print('records',len(records))

