from fractions import Fraction as F
def farey(N):
    a,b,c,d=0,1,1,N; out=[(0,1)]
    while F(c,d)<=F(1,2):
        out.append((c,d)); k=(N+b)//d; a,b,c,d=c,d,k*c-a,k*d-b
    return out
for N in (5,9,15,21):
    fs=farey(N); x1=x1t=wp=0; viol=[]
    for (k,q),(l,d) in zip(fs,fs[1:]):
        A=N*l-1;B=N*k+1; s=B*d-A*q
        x1+= s<2*min(q,d)
        if F(k,q)>=F(2,N): x1t+= s<=min(A,B)
        if k>0 and not (0<s<B): viol.append(((k,q),(l,d),s,B))
    tail=sum(1 for (k,q) in fs[:-1] if F(k,q)>=F(2,N))
    print('N',N,'steps',len(fs)-1,'X1 s<2min',x1,'| tail steps',tail,'s<=min(A,B)',x1t,"| (W') non-origin viol",viol)
    # X2: centers a/q, q<=N/2: entry edge B(v-1)<=A(w-1)
    bad=[]
    for (k,q),(l,d) in zip(fs,fs[1:]):
        if d<=N//2 and l>0:
            A=N*l-1;B=N*k+1
            if not B*(d-1)<=A*(q-1): bad.append(((k,q),(l,d)))
    print('   X2 entry edges into q<=N/2 failing:',bad)
