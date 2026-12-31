"""Small comparison on a single weighted speed. Half-period lifting only."""
from search import intervals, gcd, combinations
def blocked(S,d,N,y):
    for l,r in S:
        k=(l*y*2+d)//(2*d)
        if N*max(abs(l*y-k*d),abs(r*y-k*d))>=2*d:return False
    return True
def audit(N,B):
    # Uncovered denominators give safe unit fractions. Test each y exactly on them.
    odd=range(1,B+1,2)
    impossible={q:{y for y in odd if any(gcd(a,q)==1 and N*min(a*y%q,-a*y%q)>=2*q for a in range(1,q))} for q in range(2,N+1)}
    ct=direct=checked=bad=0
    for X in combinations(range(1,B+1),N-3):
        if gcd(*X)!=1:continue
        ct+=len(odd);todo=set(odd)
        for q in range(2,N+1):
            if all(x%q for x in X):todo.difference_update(impossible[q])
            if not todo:break
        direct+=len(odd)-len(todo)
        if not todo:continue
        d,S=intervals(X,N)
        for y in sorted(todo):
            checked+=1
            if blocked(S,d,N,y):
                print(N,X,y,'weighted fail')
                bad+=1
    assert ct==direct+checked
    print(N,B,ct,direct,checked,bad)
if __name__=='__main__':
    print('N maxX core-y-pairs solved-grid checked-intervals failures')
    for n in range(6,16):audit(n,20)
