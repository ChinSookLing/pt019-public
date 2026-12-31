"""PT019-Q161 witreplay161.py -- deterministic replay of fixed CL6 chain-level L146 witnesses (from chainwit161): for each u, the
CL6 domain gates (M.entry, dim L, M.d_all_fail), chain6_v8.handle(u) under sys.monitoring LINE events on the LOADED
selector.low_relation, the A49 table record (u, a, D, branch) appended by certify2, independent closed check 6*min >= D.
usage: python3 -I -B witreplay161.py"""
import sys, os, json, collections
sys.dont_write_bytecode = True
RUN = '/workspace/work/pt019/q161/run'; sys.path.insert(0, RUN); os.chdir(RUN)
import chain6_v8 as C8
LR = C8.CL.p['a49'].mods['selector'].low_relation.__code__
MON = sys.monitoring; TID = MON.PROFILER_ID; MON.use_tool_id(TID, 'q161r'); E = MON.events; HIT = collections.Counter()
MON.register_callback(TID, E.LINE, lambda code, line: HIT.__setitem__(line, HIT[line] + 1) if code is LR else None)
MON.set_local_events(TID, LR, E.LINE)
WIT = [[3, 5, 8, 11, 158], [3, 5, 8, 11, 157], [3, 5, 8, 11, 152], [12, 20, 32, 44, 137], [9, 15, 24, 33, 149], [15, 25, 40, 55, 131]]
ok = 0
for u in WIT:
    e, _ = C8.M.entry(u); lv = C8.M.lifts(u); dl = C8.M.rank_exact(lv); df, _ = C8.M.d_all_fail(u)
    HIT.clear(); n0 = len(C8.A49TAB)
    log, how = C8.handle(u, dict(lifts=lv, dimL=dl))
    tab = C8.A49TAB[n0:]
    a, D = (tab[-1][1], tab[-1][2]) if tab else (None, None)
    cl = bool(tab) and 0 < a < D and all(6 * min(a * v % D, D - a * v % D) >= D for v in u)
    good = bool(e) and bool(df) and how == 'table' and HIT[146] >= 1 and cl; ok += good
    print(json.dumps(dict(u=u, entry=int(bool(e)), dimL=dl, d_all_fail=int(bool(df)), route=how, a49=[list(map(str, t)) for t in tab],
                          L135=HIT[135], L144=HIT[144], L146=HIT[146], closed6=int(cl), witness=int(good))))
print('WITREPLAY: %d/%d CL6 chain-level L146 witnesses (domain gates pass, route table, L146 executed, closed 6*min>=D)' % (ok, len(WIT)))
