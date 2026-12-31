from lifts import split,ladder,odd_relation
from relations import twice,odd_sum
from midpoint import pack
def bridge(V,choose):
    # choose(other) follows R4 exactly. Only the two windows of the odd omissions.
    N=len(V)+1;X,Y=split(V,2)
    if N<6 or len(Y)!=2:return None
    A=[]
    for w in Y:
        z=choose(w)
        if z is not None:
            for a,b in ((2*z[2],2*z[3]),(2-2*z[3],2-2*z[2])):
                d=int(a)
                assert int(b)==d
                A.append((a-d,b-d))
    if not A:return None
    s=twice(A)
    if s is not None:return 'double',s,ladder(V,2,2,s)
    for k in range(3,N//2+1,2):
        r=odd_sum(A,k)
        if r:return k,r,odd_relation(V,r)
    return None
if __name__=='__main__':
 from collections import Counter
 cnt=Counter()
 for line in open('narrow.txt'):
    if not line[0].isdigit():continue
    V=tuple(map(int,line.split()))
    if len(V)<5 or sum(x%2 for x in V)!=2:continue
    P=pack(V)
    o=bridge(V,P.get)
    if o:assert o[-1]
    cnt[o[0] if o else 'uncertain']+=1
    if o and o[0]!='double':print(V,o)
 print(cnt)
