"""A03 (Hesper) KEY-17 check 2: run_all fuel.
Own interpreter transcribed directly from the frozen TFN_Spec_v02.lean (cost/step/runAux/run/init),
NOT from terminal17.machine. Budget B=(8N+1)(N+4)(1+L) computed from the formula with
L = floor(log2 max|v|)+1 (own int.bit_length). Interpreter-free bound: every executed step's
cost <= (N+4)(1+L) and steps <= 8N+1 (checked per step) => fuel <= B.
Also compares spent fuel with audit17/terminal17.scan (black box)."""
import sys, random
sys.path.insert(0,'/workspace/work/sweep/key17/a00/PT019-KEY-17-A00')
import terminal17 as T
def ibits(x): x=abs(x); return (x.bit_length()-1 if x else 0)+1   # Nat.log2 natAbs + 1
SC=[('const',2,1),('const',3,0),('load',4,3),('jlt',3,4,5),('sub',4,3,4),
    ('jlt',3,1,9),('mul',1,0,4),('const',0,1),('halt',),
    ('sub',1,1,2),('load',5,1),('jlt',3,5,13),('sub',5,3,5),
    ('jlt',5,4,15),('jmp',5),('add',4,3,5),('jmp',5)]          # FuelH.lean scanner, retyped
QC=[('const',1,1),('const',2,8),('mul',2,2,0),('add',2,2,1),('const',3,4),('add',0,0,3),('mul',0,2,0),('halt',)]
assert len(SC)==17 and len(QC)==8
def g(l,i): return l[i] if i<len(l) else 0
def s(l,i,x):
    l=list(l)
    while len(l)<=i: l.append(0)
    l[i]=x; return l
def cost(R,ins):
    op=ins[0]
    if op=='const': return ibits(ins[2])
    if op in('add','sub'): return ibits(g(R,ins[2]))+ibits(g(R,ins[3]))
    if op=='jlt': return ibits(g(R,ins[1]))+ibits(g(R,ins[2]))
    if op=='mul': return ibits(g(R,ins[2]))*ibits(g(R,ins[3]))+1
    if op=='load': return 1+ibits(g(R,ins[2]))
    return 1
def run(P,reg,mem,fuel,trace=None):
    pc=0; R=list(reg); gl=fuel
    while True:
        if gl==0: return None
        gl-=1
        if pc>=len(P): return None
        ins=P[pc]
        if ins[0]=='halt':
            if trace is not None: trace.append(1)
            return (g(R,0),g(R,1)) if fuel>=1 else None
        c=cost(R,ins)
        if c>fuel: return None
        if trace is not None: trace.append(c)
        op=ins[0]
        if op=='const': R=s(R,ins[1],ins[2]); pc+=1
        elif op=='add': R=s(R,ins[1],g(R,ins[2])+g(R,ins[3])); pc+=1
        elif op=='sub': R=s(R,ins[1],g(R,ins[2])-g(R,ins[3])); pc+=1
        elif op=='mul': R=s(R,ins[1],g(R,ins[2])*g(R,ins[3])); pc+=1
        elif op=='load': R=s(R,ins[1],g(mem,abs(g(R,ins[2])))); pc+=1
        elif op=='jlt': pc=ins[3] if g(R,ins[1])<g(R,ins[2]) else pc+1
        elif op=='jmp': pc=ins[1]
        fuel-=c
def B(N,W): L=max(abs(v) for v in W).bit_length(); return (8*N+1)*(N+4)*(1+L), (N+4)*(1+L), L
def check(W):
    N=len(W)+1; Bud,unit,L=B(N,W)
    tr=[]; out=run(SC,[N,len(W)],list(W),Bud,tr)
    m=min(abs(v) for v in W)
    assert out==(1,N*m),(W,out)
    spent=sum(tr)
    assert len(tr)<=8*N+1 and max(tr)<=unit and spent<=Bud,(W,len(tr),max(tr),unit)
    assert run(SC,[N,len(W)],list(W),spent-1) is None and run(SC,[N,len(W)],list(W),spent)==out
    z,b2,c2,s2=T.scan(tuple(W))       # author black box
    assert b2==Bud and c2==spent and s2==len(tr) and z==out,(W,b2,Bud,c2,spent)
    return spent,Bud,len(tr)
# Q program
for n in range(0,200):
    q=run(QC,[n,0],[],10**6); assert q==((8*n+1)*(n+4),1),(n,q)
rng=random.Random(20261227); cnt=0; worst=0
for N in range(2,66):
    for i in range(300):
        kind=i%6
        if kind==0: W=[rng.choice((-1,1))*rng.randint(1,2**rng.randint(1,1024)) for _ in range(N-1)]
        elif kind==1: k=rng.randint(1,300); W=[rng.choice((-1,1))*(2**k-1) for _ in range(N-1)]
        elif kind==2: k=rng.randint(1,300); W=[rng.choice((2**k,2**k-1,-(2**k))) for _ in range(N-1)]
        elif kind==3: W=[rng.choice((-1,1)) for _ in range(N-1)]
        elif kind==4:   # strictly decreasing magnitudes: min updated every row (max work)
            base=rng.randint(N,2**rng.randint(8,600)); W=[-(base-j) if j%2 else base-j for j in range(N-1)]
        else: W=[rng.randint(1,2**rng.randint(1,64)) for _ in range(N-1)]; W[rng.randrange(N-1)]=rng.choice((1,-1))*rng.randint(1,3)
        sp,bd,st=check(W); cnt+=1; worst=max(worst,sp/bd)
print('Q coeff program: n=0..199 outputs ((8n+1)(n+4),1) OK')
print('scanner fuel checks',cnt,'tables N=2..65 (300 each, |v| up to 2^1024, signed, 2^k/2^k-1 boundaries, decreasing, all ±1)')
print('  own interpreter == author scan(): budget, spent, steps, output (1,N*min) all equal; spent-1 -> none')
print('  every step cost <= (N+4)(1+L), steps <= 8N+1 => fuel <= B; max spent/B = %.4f'%worst)
for W in [(1,3),(1,16,17,19,21,23,30),(-3,)]:
    print(' ',W,'spent/B/steps',check(W))
def ok(W,a,d):
    n=len(W)+1; return 0<a<d and all(n*min((a*v)%d,d-(a*v)%d)>=d for v in W)
print('(1,3): 1/3 ok?',ok((1,3),1,3),' 1/2 ok?',ok((1,3),1,2), ' row3 at 1/3: 3*min(0,3)=0 <3')
