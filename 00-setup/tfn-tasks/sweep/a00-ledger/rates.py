"""Exact upper counts in millionths of N. No speed vectors in the sieve."""
from mix.large import F,L,cost as basecost,ppm
from functools import lru_cache
cost=lru_cache(None)(basecost)

def parts(h,o,needA,kind):
    # Upper endpoints expressed in thousandths
    h,o=F(h,1000),F(o,1000)
    w=5*(h+F(4,1000)+F(1,8192))
    g=F(6,10000)
    A=cost(0,F(2,3),4,2,w,0) if needA else 0
    B0=min(ppm(F(35,384)+F(4,L)),
           cost(0,F(1,3),4,4,w,0)+cost(F(1,3),F(1,2),8,4,w,0))
    B1=cost(F(1,2),F(2,3),8,4,2*(h+g),1)
    C=cost(F(2,3),F(5,6),2,2,2*(h+g),1)
    D1=cost(F(5,6),1,2,2,2*(o+g),kind)
    D2=cost(1,2,2,2,4*(o+F(1,10**6)),kind)
    return A,B0,B1,C,D1,D2

def check():
    # Rational verification of all allowances used in the text.
    l=F(1,50_000_000)
    ep,t,cut=F(1,5000),F(1,1250),F(1,10000)
    assert 2*ep+F(1,L)+7505*l<F(6,10000)
    assert 20005*l<F(1,1000)
    assert F(5,2)*t+F(3,L)+97502*l<F(4,1000)
    assert ep+cut+F(4,L)+36*F(1,500)**8+2*l<F(320,10**6)
    assert 4*l<F(1,10**6)
    assert 5*(F(1,100)+F(4,1000)+F(1,8192))<F(71,1000)
    assert 4*(F(1,100)+4*ep+F(2,L)+7505*l)<F(71,1000)
    assert 36*F(71,1000)**8<F(1,30_000_000)
    print('range lower upper | A(if used) B0 B1 C D1 D2 | +loss total slack (ppm)')
    slack=[]
    def test(mode,lo,hi,threshold,pieces):
        total=sum(pieces)+320
        d=threshold-total
        print(mode,lo,hi,*pieces,'+',320,total,d,flush=True)
        assert d>0
        slack.append(d)
    lo=10
    for hi in [80,100,125]:
        test('o',lo,hi,lo*1000,parts(hi,hi,True,1))
        lo=hi
    lo=0
    for hi in [110,120,130,140,150,160,170,175,180,182,183,184,185,186,187,188,190,192,195,200]:
        test('h',lo,hi,(lo*1000 if lo else 125000),parts(hi,200,lo==0,2))
        lo=hi
    print('all',len(slack),'bins, minimum slack after loss (ppm)',min(slack))
if __name__=='__main__':check()
