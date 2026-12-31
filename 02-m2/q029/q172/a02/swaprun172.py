"""PT019-Q172-A02: run chain6_v9 (stub CL as in Q170 stubrun.py) with the rank-2 centre umn.construct replaced IN MEMORY by
umn_v2.construct (the module object umn itself is the frozen one; only its attribute construct is rebound).  stdout must be
compared byte for byte with the Q170 v9 stub baseline.  usage: python3 -I swaprun172.py STUBRUN_DIR ENVDIR UMN_V2_PY MODE A1 A2"""
import sys, os, importlib.util, hashlib
sys.path.insert(0, sys.argv[1]); import stubrun
assert hashlib.sha256(open(sys.argv[3], 'rb').read()).hexdigest().startswith('60cd0040')
sp = importlib.util.spec_from_file_location('umn_v2', sys.argv[3]); U2 = importlib.util.module_from_spec(sp); sp.loader.exec_module(U2)
ns = stubrun.load(sys.argv[2], os.path.join(sys.argv[2], 'chain6_v9.py'))
ns['umn'].construct = U2.construct
{'sample': ns['sample'], 'edge': ns['edge'], 'zr': ns['zr_stress']}[sys.argv[4]](int(sys.argv[5]), int(sys.argv[6]))
