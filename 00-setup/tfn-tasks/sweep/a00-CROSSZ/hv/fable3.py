from fractions import Fraction as F
def farey(N):
    a,b,c,d=0,1,1,N; out=[(0,1)]
    while c<=N:
        out.append((c,d)); k=(N+b)//d; a,b,c,d=c,d,k*c-a,k*d-b
    return out
bad=0;n=0
for N in range(3,60):
    fs=farey(N)
    for (j,d),(f,e) in zip(fs,fs[1:]):
        if d+e>N:
            n+=1
            if not (F(e*(N-d),N*(d+e))<=1-F(d,N) and F(e*(N+d),N*(d+e))>=F(e,N)): bad+=1
print('item1 pairs',n,'fail',bad)
# item2: x = d e (t - j/d), pair 1/4<2/7 : d=4,e=7 ; second segment [29/70,41/98] pair 2/5<3/7: d=5,e=7
for (j,d),(f,e),seg in [((1,4),(2,7),(F(15,56),F(27,98))),((2,5),(3,7),(F(29,70),F(41,98)))]:
    xs=[d*e*(t-F(j,d)) for t in seg]; print('item2 pair',(j,d),(f,e),'x',xs)
V=(2,6,8,10,13,14)
print('item2 7r+4h with |4h-7r|<8 in V',[w for w in V for r in range(1,3) for h in range(1,4) if w==7*r+4*h and abs(4*h-7*r)<8],
      ' 7r+5h with |5h-7r|<10 in V',[w for w in V for r in range(1,3) for h in range(1,3) if w==7*r+5*h and abs(5*h-7*r)<10])
