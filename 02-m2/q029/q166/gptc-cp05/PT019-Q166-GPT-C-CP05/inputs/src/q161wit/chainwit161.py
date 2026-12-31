"""PT019-Q161 chainwit161.py -- try for a CL6 CHAIN-level L146 witness: u = sorted({a} + b*W) (plane family of the A49-entry
witnesses), CL6 domain gates as in chain6_v8.sample (M.entry, dim L, M.d_all_fail), then chain6_v8.handle(u) with sys.monitoring
LINE events on the loaded selector.low_relation; counts routes and L146 executions.  usage: W1,W2,W3,W4 BMAX AMAX SECONDS SEED"""
import sys, os, json, collections, random, time
from math import gcd
sys.dont_write_bytecode = True
RUN = '/workspace/work/pt019/q161/run'; sys.path.insert(0, RUN); os.chdir(RUN)
import chain6_v8 as C8
LR = C8.CL.p['a49'].mods['selector'].low_relation.__code__
MON = sys.monitoring; TID = MON.PROFILER_ID; MON.use_tool_id(TID, 'q161c'); E = MON.events; HIT = collections.Counter()
MON.register_callback(TID, E.LINE, lambda code, line: HIT.__setitem__(line, HIT[line] + 1) if code is LR else None)
MON.set_local_events(TID, LR, E.LINE)
W = [int(v) for v in sys.argv[1].split(',')]; BM, AM, secs, seed = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
rng = random.Random(seed); C = collections.Counter(); wit = []; t0 = time.time(); seen = set()
while time.time() - t0 < secs:
    b, a = rng.randint(1, BM), rng.randint(1, AM); u = sorted({a} | {b * w for w in W})
    if len(u) < 5 or tuple(u) in seen: continue
    seen.add(tuple(u)); g = 0
    for v in u: g = gcd(g, v)
    if g != 1: continue
    C['tried'] += 1; e, _ = C8.M.entry(u)
    if not e: continue
    lv = C8.M.lifts(u); dl = C8.M.rank_exact(lv) if lv else 0
    df, _ = C8.M.d_all_fail(u)
    if not df: continue
    C['R6'] += 1; HIT.clear()
    try: log, how = C8.handle(u, dict(lifts=lv, dimL=dl))
    except Exception as ex: how = 'exc:' + type(ex).__name__
    C['dim%d:%s' % (dl, how)] += 1
    if HIT[146]: wit.append(dict(u=u, dimL=dl, route=how, L146=HIT[146]))
print(json.dumps(dict(W=W, counts=dict(C), chain_L146=len(wit), first=wit[:10])))
