from fractions import Fraction as F
K=[1,2,3,5,6,7,8,9]
def nm(x): x=x%1; return min(x,1-x)
# breakpoints: where ||yx|| equals thresholds -> x=(n±c)/y; test those and midpoints
def pts(th):
    s={F(0),F(1,2)}
    for y in K:
        for n in range(0,10):
            for c in th(y):
                for v in ((n+c)/y,(n-c)/y):
                    if 0<=v<=F(1,2): s.add(v)
    s=sorted(s); out=set(s)
    for a,b in zip(s,s[1:]): out.add((a+b)/2)
    return sorted(out)
bad1=[x for x in pts(lambda y:[F(3,20)]) if sum(nm(y*x)<=F(3,20) for y in K)>=5 and x>F(1,40)]
bad2=[x for x in pts(lambda y:[F(3,20)-F(y,90)]) if x>=F(1,45) and sum(nm(y*x)<=F(3,20)-F(y,90) for y in K)>3]
print("lemma1 violations",len(bad1),"lemma2 violations",len(bad2))
