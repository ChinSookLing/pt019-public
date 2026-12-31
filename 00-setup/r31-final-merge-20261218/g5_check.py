from fractions import Fraction as F
def dist(x): x%=1; return min(x,1-x)
def ok(t,V): N=len(V)+1; return all(N*dist(t*v)>=1 for v in V)
V=(192,84,340,256,119,91,154)
print("s=261/512 t=261/2048",ok(F(261,2048),V))
print("s=1/15 all four fail", not any(ok((F(1,15)+k)/4,V) for k in range(4)))
for Q in [8,16,32,64,128,256,512,1024,2048]:
    P=Q//8; H=Q//8
    J=[j for j in range(Q//4,3*Q//4+1) if j%8]
    Bs=[]
    for c in range(1,Q//2+1):
        if c%P==0: continue
        Bs.append(sum(1 for j in J if (c*j+H-1)//Q-(c*j-H)//Q))
    Bs.sort(reverse=True); print(Q,len(J),(Bs+[0,0,0])[:3],len(J)-sum((Bs+[0,0,0])[:3]))
