"""PT019-Q109 CL7 substitute summary (TEST): logs/cl7_{45,46}.tsv; stdout prefix vs Q058 chain7a/b.out (target dim L = 3 lines)."""
import collections
REF = {45: '/workspace/work/pt019/q029/q099/frozen/q058/chain7a.out', 46: '/workspace/work/pt019/q029/q099/frozen/q058/chain7b.out'}
T = collections.Counter()
for s in (45, 46):
    R = [l.rstrip('\n').split('\t') for l in open('logs/cl7_%d.tsv' % s) if not l.startswith('#')][1:]
    a = open('logs/cl7_%d.tsv.stdout' % s).read().splitlines(); b = open(REF[s]).read().splitlines()
    site = collections.Counter(r[0] for r in R); dom = collections.Counter((r[0], r[3] != 'out-of-domain(>5 distinct)') for r in R)
    ind = [r for r in R if r[3] != 'out-of-domain(>5 distinct)']
    br = collections.Counter(r[7] for r in ind)
    c = dict(calls=len(R), in_domain=len(ind), v1_ok=sum(r[5] == 'OK' for r in ind), v2_ok=sum(r[6] == 'OK' for r in ind),
             same=sum(r[8] == '1' for r in ind), certS2=sum(r[9] == '1' for r in ind), certVals=sum(r[10] == '1' for r in ind),
             max_entry=max(max(map(abs, map(int, r[1].split(',')))) for r in R))
    T.update({k: v for k, v in c.items() if k != 'max_entry'})
    print('seed %d: sites %s; %s; v2 branches %s; stdout lines %d, first 4 (dim L = 3) == ref first 4: %s'
          % (s, dict(site), c, dict(sorted(br.items())), len(a), a[:4] == b[:4]))
print('TOTAL', dict(T))
