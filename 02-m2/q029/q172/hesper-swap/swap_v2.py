# PT019-Q172 Hesper swap replay (real cl7load): frozen umn module object, construct rebound to umn_v2.construct; then run chain6_v9.py unchanged.
import sys, os, hashlib, importlib.util, runpy
H=os.path.dirname(os.path.abspath(__file__))
def ld(n,p):
    s=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
assert hashlib.sha256(open(os.path.join(H,'umn_v2.py'),'rb').read()).hexdigest()=='60cd0040e8d1a97d8aa75a18e0341fa818f6c3f9b90189d20591649c5abc7824'
sys.path.insert(0, os.path.join(H,'frozen','q052'))
import umn
U2=ld('umn_v2',os.path.join(H,'umn_v2.py')); umn.construct=U2.construct
sys.path.pop(0)
sys.argv=[os.path.join(H,'chain6_v9.py')]+sys.argv[1:]
runpy.run_path(sys.argv[0], run_name='__main__')
