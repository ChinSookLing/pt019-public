from d3check import hit
import itertools
for N,C in [(5,[2,3]),(7,[2,4,5,6]),(6,[6,10,15])]:
    bad=[(s,b) for s in range(1,61) for b in range(s,61) if hit(N,C+[s,b]) is None]
    print(N,C,'fails s<=b<=60:',bad[:5],len(bad))
