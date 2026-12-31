from fractions import Fraction as F
import math
def delta(V):
    # exact max over t of min ||v t||: optimum at t = (k ± j)/(v_i ± v_j)-type points; brute over candidates a/D with D = v_i+v_j or |v_i-v_j| and also 2v_i
    cands=set()
    for x in V:
        for y in V:
            for D in {x+y,abs(x-y),2*x}:
                if D>0:
                    for a in range(0,D+1): cands.add(F(a,D))
    def g(t): return min(min((v*t)%1,1-(v*t)%1) for v in V)
    return max(g(t) for t in cands)
print("(1,3,4)",delta((1,3,4)))
print("(1,3,4,5)",delta((1,3,4,5)),"(1,4,5,6)",delta((1,4,5,6)))
print("(2,6,7,8,10,13,14)",delta((2,6,7,8,10,13,14)))
print("theta4",math.asin(math.sqrt(10)/4)/math.pi, 2/7)
c=math.sqrt(10)/math.pi
print("N<=76:", [N for N in range(70,80) if 2*N/(2*N-1)>c], "limit",c)
# true check of theta_N*N vs 2N/(2N-1) for N 5..80
bad=[N for N in range(5,90) if not math.asin(math.sqrt(10)/N)/math.pi < 2/(2*N-1)]
print("first N where theta_N >= 2/(2N-1):", bad[:3])
