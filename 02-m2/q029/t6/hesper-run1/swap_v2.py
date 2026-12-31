# PT019-T6 Hesper (2026-12-11): real cl7load run of chain6_v10.py (unchanged, 33ab17e7...) with the frozen umn module object's
# construct rebound IN MEMORY to umn_v2.construct (60cd0040...), same loader as Q172 hesper-swap/swap_v2.py; + call counter to stderr.
import sys, os, hashlib, importlib.util, runpy, atexit
H=os.path.dirname(os.path.abspath(__file__))
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def ld(n,p):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
TGT=os.environ.get('T6_TARGET','chain6_v10.py')
assert sha(os.path.join(H,'umn_v2.py'))=='60cd0040e8d1a97d8aa75a18e0341fa818f6c3f9b90189d20591649c5abc7824'
assert sha(os.path.join(H,TGT)) in ('33ab17e79e666543dcdce9a5928b38540bc546a7b74b5d80d7006d7f38bf7f60','38cfa06a242e58c1460ebd4d83d3226fe835fe02181b72a74093d92c5ff38a18')
sys.path.insert(0, os.path.join(H,'frozen','q052'))
import umn
assert sha(umn.__file__)=='e1e0daeb2468f9c9a7883f45d655673ffde4a130138e48f330ef895d7c9e03c0'
U2=ld('umn_v2',os.path.join(H,'umn_v2.py'))
_N=[0]
def construct(A):
    _N[0]+=1; return U2.construct(A)
umn.construct=construct
atexit.register(lambda: sys.stderr.write('T6 UMN_V2 BIND %s calls=%d target=%s\n' % (sha(U2.__file__), _N[0], TGT)))
sys.path.pop(0)
sys.argv=[os.path.join(H,TGT)]+sys.argv[1:]
runpy.run_path(sys.argv[0], run_name='__main__')
