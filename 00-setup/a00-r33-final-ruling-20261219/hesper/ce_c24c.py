import sys; sys.path.insert(0,'/workspace/work/r33/final/source/a02/lib'); sys.path.insert(0,'/workspace/work/r33/final/source/a02')
from fractions import Fraction as F
import c27
def m(V,t,N): return min(N*min((t*v)%1,1-(t*v)%1)-1 for v in V)
for V,t in [((216,1080,28878,22458,1,16171,2),F(19,96)),((3024,15120,422598,349674,1,226831,2),F(19,102))]:
    print(V,"select_c:",c27.select_c(V),"t",t,"min margin",m(V,t,8))
