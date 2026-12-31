"""PT019-Q067: max alpha tries per F5-INT centre call over all 4-sets in 1..60 with three multiples of 5 (TEST).
Counts line events at f5int.py L26 (alpha_step loop body) per top-level F5int call; frozen code via cl7load.
usage: python3 -I -B alpha_max.py"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cl7load as L
j = L.CL7(ns='amax', with_f5=True); code = j.f5.alpha_step.__code__; cnt = [0]
def tr(fr, ev, a):
    if fr.f_code is code:
        def loc(f2, e2, a2):
            if e2 == 'line' and f2.f_lineno == 26: cnt[0] += 1
            return loc
        return loc
best = None; n = 0; hist = {}
for c in itertools.combinations(range(1, 61), 4):
    if sum(x % 5 == 0 for x in c) != 3: continue
    n += 1; cnt[0] = 0; sys.settrace(tr); r = j.f5_centre(list(c)); sys.settrace(None)
    hist[cnt[0]] = hist.get(cnt[0], 0) + 1
    if best is None or cnt[0] > best[0]: best = (cnt[0], c, r)
print('inputs=%d alpha-try histogram=%s max=%d at %s -> (branch,d,a,strict,qs)=%s; code bound 2x5=10; RESULT TEST'
      % (n, dict(sorted(hist.items())), best[0], best[1], best[2]))
