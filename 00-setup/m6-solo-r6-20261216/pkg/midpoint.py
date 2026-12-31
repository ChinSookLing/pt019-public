from fractions import Fraction as F
from itertools import combinations,product
from math import floor,ceil
from styles import slides

def pack(V):
    return {w:max(slides(V,j),key=lambda z:(z[3]-z[2],-z[2])) for j,w in enumerate(V)}
def ok(V,t):
    a=t.numerator;D=t.denominator
    return all(min(a*x%D,-a*x%D)*(1+len(V))>=D for x in V)
def choices(P):
    for (x,(_,_,l,r,_)),(y,(_,_,a,b,_)) in combinations(P.items(),2):
        for sign,c in product([1,-1],[0,1]):
            if sign==1:u,v=l+a,r+b
            else:u,v=l-b,r-a
            yield (x,y,sign,c),(u+c)/2,(v+c)/2
def sweep(V,L,R):
    N=len(V)+1
    holes=[]
    for x in V:
        low=floor(x*L-F(1,N))+1
        high=ceil(x*R+F(1,N))-1
        assert high-low+1<=ceil(x*(R-L)+F(2,N))
        for h in range(low,high+1):
            holes.append((F(N*h-1,N*x),F(N*h+1,N*x),x))
    t=L
    for a,b,x in sorted(holes):
        if a>=t: break
        if b>t:
            t=b
            if t>R:return None
    assert ok(V,t)
    return t
def find(V,P):
    for key,L,R in choices(P):
        t=sweep(V,L,R)
        if t is not None:return key,L,R,t
def fail(P):
    return {w:z for w,z in P.items() if not z[-1]}
if __name__=='__main__':
    from collections import Counter
    stat=Counter()
    for l in open('narrow.txt'):
        if not l[0].isdigit():continue
        V=tuple(map(int,l.split()));H=fail(pack(V))
        if len(H)>=2:stat[find(V,H) is not None]+=1
    print('two or more trapped',sum(stat.values()),'success',stat[True],'miss',stat[False])
    V=(1,4,5,6,7,9,11,13,16,17,23)
    P=pack(V);key,L,R,t=find(V,{w:P[w] for w in (4,11,13,16,17,23)})
    print(key,L,R,t)
    assert t==F(61,204)
    print('fold',[min(61*x%204,-61*x%204) for x in V])
    V=(7,14,23)
    H=fail(pack(V))
    assert set(H)=={14,23} and find(V,H) is None
    for key,L,R in choices(H):print('miss',key,L,R)
