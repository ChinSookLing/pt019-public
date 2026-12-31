from fractions import Fraction as F
def d3(vs,t,N=None):
    a,d=t.numerator,t.denominator;N=N or len(vs)+1
    if not 0<a<d: return False,None
    m=[N*min(a*abs(v)%d,d-a*abs(v)%d)-d for v in vs]; return all(x>=0 for x in m),m
