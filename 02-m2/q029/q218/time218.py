"""PT019-Q218 time218.py: python3.12 -I time218.py RUNDIR -> runtime summary (NOT deterministic, not part of h): per LR7 exit call
time (lr7) and old r7_read time on the same call (old, includes family_prep), from a/*.err TIME lines; job walls from rc.txt."""
import sys, glob, re, statistics as S
RD = sys.argv[1]; lr, old, disp = [], [], []
for p in sorted(glob.glob(RD + '/a/*.err')):
    for l in open(p):
        m = re.match(r'TIME (.*) (lr7|old|dispatch|chain_zr) ([\d.]+) s', l.strip())
        if m: {'lr7': lr, 'old': old}.get(m.group(2), disp).append((float(m.group(3)), m.group(1).strip()))
for name, v in (('LR7 exit call (lr7_read incl. lr7ip.solve)', lr), ('old r7_read on the same call (incl. family_prep)', old), ('dispatch7 / chain_zr per input', disp)):
    if v: print('%-50s n=%d median %.4f s max %.4f s (%s)' % (name, len(v), S.median(x for x, _ in v), max(v)[0], max(v)[1]))
for l in open(RD + '/rc.txt'): print('wall', l.strip())
