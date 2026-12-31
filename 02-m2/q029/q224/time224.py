"""PT019-Q224 time224.py: python3.12 -I time224.py RUNDIR -> runtime table (TEST facts, NOT deterministic, not hashed): q/*.rt.json of
RUNDIR next to the Q221 v6-lr7 rows (q221/runs/h1, h2 r/v6/*.rt.json, same jobs, same machine), and rc.txt (per-job wall + loadavg)."""
import sys, os, json, glob
RD = sys.argv[1]; Q221 = '/tmp/pt019a/02-m2/q029/q221/runs'
def rt(p):
    return json.load(open(p)) if os.path.exists(p) else None
print('%-9s | %-30s | %-30s | %-26s | %s' % ('job', 'Q224 FP1 wall_s / user_s / RSS', 'Q221 v6 h1 wall / user / RSS', 'Q221 v6 h2 wall / user', 'load before/after (Q224)'))
for job in ('edge', 'replay45', 'xs0_55', 'xs0_60', 'xs0_100'):
    d = rt('%s/q/%s.rt.json' % (RD, job)); a = rt('%s/h1/r/v6/%s.rt.json' % (Q221, job)); b = rt('%s/h2/r/v6/%s.rt.json' % (Q221, job))
    print('%-9s | %9.3f / %8.3f / %7d | %9.3f / %8.3f / %7d | %9.3f / %8.3f   | %s / %s' % (job, d['wall_s_script'], d['ru_utime_s'], d['ru_maxrss_kib'],
          a['wall_s_script'], a['ru_utime_s'], a['ru_maxrss_kib'], b['wall_s_script'], b['ru_utime_s'],
          ' '.join('%.2f' % v for v in d['loadavg_before']), ' '.join('%.2f' % v for v in d['loadavg_after'])))
for l in open(RD + '/rc.txt'): print('rc', l.rstrip())
