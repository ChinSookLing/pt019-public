"""Tests of peak recovery, rational gap, audit checker and hard cases."""
from audit import yes
from decide import decide,recover
from check_no import load,check,dump
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from copy import deepcopy
def main():
    count=0
    for n in range(1,5):
        for V in combinations(range(1,10),n):
            if gcd(*V)!=1:continue
            W=max(V);gaps=[]
            for i in V:
                for j in V:
                    d=i+j
                    gaps.extend(F(min(min(k*v%d,-k*v%d) for v in V),d) for k in range(1,d))
            alpha=max(gaps)
            for target in (alpha,alpha+F(1,2*W*alpha.denominator)):
                if target>F(1,2):continue
                p=target.numerator;q=target.denominator
                t,no,st=decide(V,p,q)
                if target==alpha:
                    assert t and t.denominator<=2*W and yes(V,p,q,t.numerator,t.denominator)
                else:assert t is None and check(V,p,q,load(dump(no)))
                count+=1
    print('threshold checks',count)
    V=(1,2,3,4,5);s=load(open('negative.json').read())
    assert check(V,167,1000,s)
    for change in range(3):
        wrong=deepcopy(s)
        if change==0:wrong[-1].pop(next(iter(wrong[-1])))
        if change==1:wrong[1][0]=wrong[1][1][:]
        if change==2:wrong[2][0]=-1
        try:check(V,167,1000,wrong)
        except (ValueError,StopIteration):pass
        else:raise AssertionError('accepted tampering')
    print('altered certificates rejected',3)
    for V in [(2,3,4,5,6,14),(46657,46662,699876,700056,701136,707616),tuple(range(1,13)),(1,2**2048+1,2**2049-1)]:
        t,no,st=decide(V)
        a,b=t.numerator,t.denominator
        assert yes(V,1,len(V)+1,a,b) and b<=2*max(V)
        print('N',len(V)+1,'maxbits',max(V).bit_length(),'time',t if max(V).bit_length()<100 else ('bit lengths',a.bit_length(),b.bit_length()),st)
if __name__=='__main__':main()
