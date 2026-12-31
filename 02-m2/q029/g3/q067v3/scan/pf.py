import sys
def pf(u):
    for i in range(6):
        for j in range(i+1,6):
            D=u[i]+u[j]
            for a in range(1,D):
                for v in u:
                    r=a*v%D
                    if 7*min(r,D-r)<D: break
                else: return a,D
    return None
