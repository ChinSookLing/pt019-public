import sys,importlib.util
def ld(n,p):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
Z=ld('umnz',sys.argv[1]);V=ld('umn2',sys.argv[2])
for k in (40,52,53,61,200,1100):
    x=2**k;S=[(x,1),(x+1,1),(2*x+1,2)]
    for nm,M in (('frozen',Z),('v2',V)):
        try: r=M.construct(S)
        except Exception as e: r=type(e).__name__
        print(k,nm,r if not isinstance(r,tuple) or len(str(r))<80 else str(r)[:80])
