"""Replay the finite covering certificates. No external modules or search routines."""
import gzip, pathlib, sys
if not __debug__: raise RuntimeError('Run without -O')
root=pathlib.Path(__file__).resolve().parent
def integers(f):
    tail=b''
    while chunk:=f.read(262144):
        pieces=(tail+chunk).split(b' ')
        tail=pieces.pop()
        yield from map(int,pieces)
    if tail.strip(): yield int(tail)
def verify(f,N):
    n,b,q=map(int,f.readline().split())
    assert n==N and n<=b<=3*n and q>0
    pool=[]
    for i in range(q):
        d,k=map(int,f.readline().split())
        assert 1<=d<=b and 0<=k<d
        den=n*d
        a=n*k+1
        assert 0<a<den
        mask=0
        for w in range(1,b+1):
            r=(a*w)%den
            if n*min(r,den-r)<den: mask |= 1<<w
        pool.append(mask)
    tok=integers(f)
    def get():
        j=next(tok)
        assert 0<=j<len(pool)
        return pool[j]
    nodes=0
    def prove(chosen,excluded):
        nonlocal nodes
        nodes+=1
        assert not chosen&excluded
        need=n-chosen.bit_count()
        assert need>0
        code=next(tok)
        if code==-1:
            assert get() & ~excluded==0
        elif code==0:
            union=chosen
            for _ in range(need):
                left=get() & ~excluded
                assert left and not left&union
                union|=left
        elif code==1:
            s=next(tok)
            assert 1<=s<=need
            for _ in range(s):
                left=get() & ~excluded
                assert left.bit_count()==1 and not left&chosen
                chosen |= left
            if s<need: prove(chosen,excluded)
        elif code==2:
            x=next(tok)
            assert 1<=x<=b and not (chosen|excluded)&(1<<x)
            prove(chosen,excluded|(1<<x))
            if need>1: prove(chosen|(1<<x),excluded)
        else: raise ValueError(code)
    prove(0,0)
    assert next(tok,None) is None
    return b,nodes
if __name__=='__main__':
    works=[];total=0
    print('N  upper_bound  checked_nodes')
    for n in range(2,257):
        with gzip.open(root/'cert'/f'{n}.gz','rb') as f:b,t=verify(f,n)
        assert b>=19*n//10
        if n>=44 and b>=9*n//4-30:works.append(n)
        total+=t
        print(n,b,t)
    print('Nodes',total)
    print('ATP finite checks 44..119 excluded',sorted(set(range(44,120))-set(works)))
