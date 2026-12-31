from reduce_n import *
import csv
from collections import Counter
c=Counter()
with open('r3.tsv') as src,open('times.tsv','w',newline='') as out:
 w=csv.writer(out,delimiter='\t',lineterminator='\n')
 w.writerow(['N','V','a','D','minimum_integer_margin','nodes'])
 for row in csv.DictReader(src,delimiter='\t'):
    if row['pieces']!='0':continue
    V=tuple(map(int,row['V'].split(',')))
    N=len(V)+1
    t,cert,h=decide(V)
    assert t and not cert
    a,D=t.numerator,t.denominator
    margin=min(N*min(a*v%D,-a*v%D)-D for v in V)
    assert margin>=0
    w.writerow([N,row['V'],a,D,margin,h['nodes']])
    c[N,h['nodes']]+=1
print(sum(c.values()),sorted(c.items()))
