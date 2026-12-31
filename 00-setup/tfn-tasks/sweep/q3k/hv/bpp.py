import itertools
N=8;P=13
pool=[v for v in range(1,15) if v!=13]
def Yc(C,Dmax):
    out=[]
    for D in range(2,Dmax+1):
        for a in range(1,D):
            if all(N*min(a*w%D,D-a*w%D)>=D for w in C): out.append((a,D))
    return out
bad=[];tot=0
for C in itertools.combinations(pool,6):
    Y=Yc(C,120)
    for b in range(15,105):
        tot+=1
        if not any(N*min(a*b%D,D-a*b%D)>=D for a,D in Y): bad.append((C,b))
print(tot,len(bad),bad[:5])
