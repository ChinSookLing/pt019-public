from gate26 import *
for m in (1,17,10**3):
 K=20*m;V=(1,2,K,K+1)
 def B(x):return 3*K*x-5*C(x)
 for full in [False,True]:
    t,h=slab(V,(K,K+1),0,F(1,4),full)
    print('affine',m,full,t,h)
    assert t==F(K+1,5*K) and h['size']==B(5*m) and h['votes']==[B(4*m),B(2*m)] and h['total']==B(5*m)-B(4*m)
for m in (1,7,10**10,2**128):
 K=84*m
 t,h=train((1,3,7),(3,7),F(1,4),K,K//4,F(1,K))
 print('train',m,t,h)
 assert t==F(13,28) and h['total']==3*m and h['raw']==-5*m and h['weights'][0,1]==8*m
for V in ((1,),(-2,2),(1,3,7),(1,2,3,4),(1,3,7,9),(1,2,3,4,5),(2,3,4,9,14),(6,18,42),(1,2,3,4,5,6)):
 t,h=starts(V)
 N,U=norm(V)
 pts={}
 for v in U:
    for i in range(v):
        x=F(N*i+1,N*v)
        if ok(N,V,x):pts.setdefault(x,v)
 assert h==[list(pts.values()).count(v) for v in U] and t==min(pts,default=None)
 print('starts',V,t,h)
