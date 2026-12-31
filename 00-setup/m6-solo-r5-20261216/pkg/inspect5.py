from styles import *
from collections import Counter
def examine(V):
 n=len(V)
 a=[max(slides(V,j),key=lambda z:(z[3]-z[2],-z[2])) for j in range(n)]
 return tuple(V[j] for j in range(n) if a[j][-1])
if __name__=='__main__':
 t=[tuple(map(int,x.split())) for x in open('narrow.txt') if x[0].isdigit()]
 for n in range(3,12):
  z=[(v,examine(v)) for v in t if len(v)==n]
  print(n,Counter(len(r) for v,r in z),sorted(z,key=lambda a:len(a[1]))[:4])
