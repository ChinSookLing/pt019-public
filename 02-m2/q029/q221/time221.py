"""PT019-Q221 time221.py: python3.12 -I time221.py RUNDIR -> runtime table (TEST facts, NOT deterministic, not hashed): per job and config
wall clock of the script under rt221.py, process peak memory ru_maxrss (KiB), user/sys CPU, from r/*/*.rt.json; plus rc.txt."""
import sys, os, json, glob
RD = sys.argv[1]
print('%-9s %-3s %10s %10s %12s %9s %9s' % ('job', 'cfg', 'wall_s', 'total_s', 'maxrss_KiB', 'user_s', 'sys_s'))
for p in sorted(glob.glob(RD + '/r/*/*.rt.json')):
    d = json.load(open(p)); job = os.path.basename(p)[:-len('.rt.json')]
    print('%-9s %-3s %10.3f %10.3f %12d %9.3f %9.3f' % (job, d['cfg'], d['wall_s_script'], d['wall_s_total'], d['ru_maxrss_kib'], d['ru_utime_s'], d['ru_stime_s']))
for l in open(RD + '/rc.txt'): print('rc', l.rstrip())
