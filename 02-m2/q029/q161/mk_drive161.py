# PT019-Q161: drive161.py = Q150 drive150.py with the CL6 target re-pointed to chain6_v8.py (q161/run tree); exact replacements only.
import hashlib, sys
src = open('/tmp/pt019a/02-m2/q029/q150/drive150.py').read()
def rep(o, n):
    global src
    assert src.count(o) == 1, o; src = src.replace(o, n)
rep("RUN = '/workspace/work/pt019/q137/run'; CH = os.path.join(RUN, 'chain6_v7.py')",
    "RUN = '/workspace/work/pt019/q161/run'; CH = os.path.join(RUN, 'chain6_v8.py')")
rep("PIN['chain6_v7.py'] = sha(CH); assert PIN['chain6_v7.py'] == '2a784d77a7cf390da4b2301120e4a5dd609e16beca05f5b81f6119aaac418828'",
    "PIN['chain6_v8.py'] = sha(CH); assert PIN['chain6_v8.py'] == 'c54ee37608a73ef8285758ae22bab20b8e80c9ed0e4ff3efcc01d17f8a773d50'")
open('drive161.py', 'w').write(src); print(hashlib.sha256(src.encode()).hexdigest())
