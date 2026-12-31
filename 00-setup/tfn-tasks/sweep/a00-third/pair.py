"""A test using only the beta projection and data of row pairs.
All decisions in filters() are independent of the parent projection.
"""
from cells import *

def costs(V):
    A,E,U,lam,r=coordinates(V)
    N=len(V)+1
    ls=[]
    for i,j in combinations(range(len(V)),2):
        s=V[i]+V[j]
        g=gcd(V[i],V[j])
        K=U[j]*E[i]-U[i]*E[j]
        if not K:continue
        if K<0:i,j,K=j,i,-K
        T=(s-1)//(g*N)*g
        ls.append(((F(s,N-1)-T)/K,i,j,K,T))
    return sorted(ls)

def filters(V,W,h,n):
    A,E,U,lam,r=coordinates(V)
    eta=costs(V)
    one,two=eta[0][0],eta[1][0]
    assert one>F(lam,3*len(V)*(len(V)+1))/rad(V,A)
    assert all(V[i]+V[j]-2*T>h*K for _,i,j,K,T in eta)
    vals=[lam*z-r*x for x,z in reps(V,n)]
    a,b=min(vals),max(vals)
    q=h*floor(a/h)
    gap=[a-q,q+h-b]
    left=[];right=[]
    for cost,i,j,K,T in eta:
        if cost<=gap[0] and V[i]-V[j]*(W[i]-1)+K*q<=T:
            left.append((i,j))
        if cost<=gap[1] and V[j]-V[i]*(W[j]-1)-K*(q+h)<=T:
            right.append((i,j))
    basic=min(gap)<one or max(gap)<two
    assert not (b-a+one+two>h and not basic)
    # distinct pairs are compulsory: the same index pair cannot be reused.
    new=not any(x!=y for x in left for y in right)
    assert new or not basic
    return a,b,q,left,right,(min(gap)<one, max(gap)<two, b-a+one+two>h, basic, new)

def evaluate(V,show=False):
    if show:print('guard',V,'M',peak(V)[0],'eta',costs(V)[:2])
    result=Counter()
    for l,k,h,W,n,L,R,code in full_table(V):
        a,b,q,left,right,fs=filters(V,W,h,n)
        if show:
            print('  n',n,'I',a,b,'q',q,'J',L,R,'test',fs,'residual left/right',left,right)
        for t,ls in ((q,left),(q+h,right)):
            if L<=t<=R:continue
            if t<L and t==q:assert left
            if t>R and t==q+h:assert right
        if fs[-1]:
            assert code=='1' and (L<=q<=R or L<=q+h<=R)
        result.update(dict(zip(('one','two','length','basic','bounded'),map(int,fs))))
        result.update({'all':1,'exact':int(code=='1')})
    return result

if __name__=='__main__':
    rows=Counter()
    records=Counter()
    need=[]
    for V in narrow():
        c=evaluate(V)
        records.update(c)
        rows.update({w:int(t>0) for w,t in c.items()})
        if not c['one']:need.append(V)
    print('rows',rows)
    print('records',records)
    print('need distinctness',sorted(need))
    assert rows['basic']==152 and rows['one']==150
    assert sorted(need)==[(1,3,4,7),(3,5,8,11)]
    for V in sorted(need):
        evaluate(V,True)
    V=(1,3,4,7,25)
    test=evaluate(V,True)
    assert test['all']==6 and test['exact']==4 and not test['basic'] and test['bounded']
    assert peak(V)[0]==F(5,26) and check_min(V)[-1]==F(7,18)
    assert all(6*min((7*v)%18,(-7*v)%18)>=18 for v in V)
    n=(0,0,0,1,3)
    A=closest(V)
    W=(1,1,2,3,9)
    assert tuple(v-2*a for v,a in zip(V,A))==W
    assert all(1<=2*w-5*r<=4 for r,w in zip(n,W))
    assert all(7<=19*v-42*(a+r)<=35 for v,a,r in zip(V,A,n))
    assert filters(V,W,1,n)[3]==[]
    print("same word",n,"u=2/5 q=-1 b=-1 t=19/42")
