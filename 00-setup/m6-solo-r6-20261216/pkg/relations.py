from math import ceil
from lifts import *
from itertools import combinations_with_replacement
def cells(X,N):
    a=[(F(0),F(1))]
    for x in X:
        b=[]
        for j in range(x):
            L,R=F(N*j+1,N*x),F(N*j+N-1,N*x)
            for l,r in a:
                if max(l,L)<=min(r,R):b.append((max(l,L),min(r,R)))
        a=sorted(b)
    return a
def twice(A):
    for a,b in A:
        for c,d in A:
            for h in (0,1):
                if max(a,(c+h)/2)<=min(b,(d+h)/2):return max(a,(c+h)/2)
def odd_sum(A,r=3):
    for ends in combinations_with_replacement(A,r):
        total=ceil(sum(a for a,b in ends))
        if total<=sum(b for a,b in ends):
            room=total-sum(a for a,b in ends)
            ans=[]
            for a,b in ends:
                jump=min(room,b-a);ans.append(a+jump);room-=jump
            return tuple(ans)
if __name__=='__main__':
    V=(2,6,7,8,10,13,14);X,Y=split(V,2)
    A=cells(X,8)
    print('N=8, core',X)
    for a,b in A:print(a,b)
    print('double',twice(A))
    assert twice(A) is None
    print('triple',odd_sum(A))
    r=(F(1,6),F(3,8),-F(13,24))
    print('chosen',r,'final',odd_relation(V,r))
    from collections import Counter
    stat=Counter()
    for line in open('narrow.txt'):
        if not line[0].isdigit():continue
        V=tuple(map(int,line.split()));N=len(V)+1
        X,Y=split(V,2)
        if N<6 or len(Y)!=2:continue
        A=cells(X,N)
        s=twice(A);r=odd_sum(A)
        if s is not None:
            assert ladder(V,2,2,s);stat['double']+=1
        elif r is not None:
            assert odd_relation(V,r);stat['triple only']+=1
        else:
            print('triple absent',V,X); u=odd_sum(A,5); print('five',u,'time',odd_relation(V,u)); assert odd_relation(V,u);stat['five only']+=1
    print(stat)
