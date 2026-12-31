from fractions import Fraction as F
def dist(x): x%=1; return min(x,1-x)
def ok(t,V): N=len(V)+1; return all(N*dist(t*v)>=1 for v in V)
def veto(r,w,d=5):
    return sorted(k for k in range(d) if 8*dist(w*(r+k)/d)<1)
V=(55,310,250,80,19,534,41)
t=F(177,640); print("G7 t=177/640",ok(t,V),[ (177*v)%640 for v in V],[8*min((177*v)%640,640-(177*v)%640)-640 for v in V])
for j in (14,17,3):
    s=F(j,128); X=(11,62,50,16)
    print("j",j,"X safe",all(8*dist(x*s)>=1 for x in X),[veto(s,w) for w in (19,534,41)])
print("any t<1 with D=5*128*k? earliest exact not needed")
V2=(5,20,35,45,1,3,8); print("switch ex 44/160",ok(F(44,160),V2))
# small table
for Q in [16,32,64,128,256]:
    P=Q//8
    J=[j for j in range(Q//8,7*Q//16+1) if j%4]
    best=[]
    for c in range(1,Q//2+1):
        if c%P==0: continue
        B=0
        for j in J:
            f=min(c*j%Q,(-c*j)%Q)
            if 16*f<2*Q or 16*f>7*Q: B+=1
        best.append((B,c))
    m=max(best)[0]; print(Q,len(J),m,len(J)-2*m,[c for B,c in best if B==m] if Q==32 else '')
