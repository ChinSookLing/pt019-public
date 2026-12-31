"""PT019-Q161 witv161.py -- verify L146 witnesses at the REAL A49-T01 interface used by the CL6 chain: chain6_v8 is imported as a
module (run tree; cl7load v3.1 full-SHA + zip-member + AST gate + capability proxies, A49 package a67b381d...), each speeds tuple
goes through CL.a49_select (loader wrapper: return type pinned + closed 6*min >= D on |u|).  L146 execution is observed with
sys.monitoring LINE events on the LOADED selector.low_relation code object (nothing patched).  Independent closed check
6*min(a|v| mod D, D - .) >= D recomputed here.  Chain-entry test: for u = sorted |speeds| / gcd, the CL6 domain gates
M.entry(u), dim L, M.d_all_fail(u) are evaluated and, if all pass, handle(u) is run under the same LINE observer.
usage: python3 -I -B witv161.py WITNESS_JSON N"""
import sys, os, json, collections
from math import gcd
sys.dont_write_bytecode = True
RUN = '/workspace/work/pt019/q161/run'; sys.path.insert(0, RUN); os.chdir(RUN)
import chain6_v8 as C8
SEL = C8.CL.p['a49'].mods['selector']; LR = SEL.low_relation.__code__
MON = sys.monitoring; TID = MON.PROFILER_ID; MON.use_tool_id(TID, 'q161w'); E = MON.events; HIT = collections.Counter()
def ln(code, line):
    if code is LR: HIT[line] += 1
MON.register_callback(TID, E.LINE, ln); MON.set_local_events(TID, LR, E.LINE)
W = json.load(open(sys.argv[1]))['first']; N = int(sys.argv[2]); out = []
for w in W[:N]:
    sp = tuple(w['speeds']); HIT.clear()
    r = C8.CL.a49_select(sp); a, D = r.time.numerator, r.time.denominator
    closed = 0 < a < D and all(6 * min(a * abs(v) % D, D - a * abs(v) % D) >= D for v in sp)
    l146 = HIT[146]; g = 0
    for v in sp: g = gcd(g, v)
    u = sorted(abs(v) // g for v in sp); e, _ = C8.M.entry(u)
    rec = dict(speeds=sp, branch=r.branch, t='%d/%d' % (a, D), closed6=int(closed), L146_line_events=l146, L144=HIT[144],
               chain_u=u, entry=int(bool(e)))
    if e:
        lv = C8.M.lifts(u); dl = C8.M.rank_exact(lv) if lv else 0; df, _ = C8.M.d_all_fail(u); rec.update(dimL=dl, d_all_fail=int(bool(df)))
        if df and dl in (1, 2, 3, 4):
            HIT.clear(); log, how = C8.handle(u, dict(lifts=lv, dimL=dl)); rec.update(chain_route=how, chain_L146=HIT[146])
    out.append(rec)
for r in out: print(json.dumps(r))
print('WITV: %d witnesses; A49 entry L146 executed %d; closed 6*min>=D %d; CL6 chain-entry in R6 domain %d'
      % (len(out), sum(1 for r in out if r['L146_line_events']), sum(r['closed6'] for r in out), sum(r['entry'] for r in out)))
