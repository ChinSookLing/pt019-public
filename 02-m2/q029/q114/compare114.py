"""PT019-Q114 (Hesper, A03; TEST): field-by-field compare of a Q114 rerun tree against the CPython 3.12.16 logs (Q109, Q111)
and the CPython 3.13.5 logs (Q112).  usage: python3 compare114.py TREE LABEL > compare114_LABEL.out
TREE = folder holding q109/run/out, q109/logs, q111/logs of the rerun (K11 result or a sandbox pilot).
Per file: IDENTICAL (bytes equal) or DIFFERENT.  For DIFFERENT files the lines are split into fields (tab, or ' | ' / ';' /
', ' inside JSON-like .stats) and every differing field is classified:
  version  -- a python version string (3.12.16 / 3.13.5 / 3.14.x) or the 'python' key
  path     -- an absolute path (sandbox /workspace/... vs K11 /home/...), only on stderr binding lines
  time     -- wall / seconds columns (sec, E1s, E2s, wall_s, wall=, time-like floats)
  order    -- rc*.txt: same lines, other completion order; OUT.sha256: same lines, other sort order (locale collation)
  RESULT   -- anything else (a result field).  RESULT differences are listed in full.
A file counts as 'result-identical' when it has no RESULT difference."""
import os, re, sys, hashlib, json
B = '/workspace/work/pt019'
TREE, LABEL = sys.argv[1], sys.argv[2]
REFS = [('3.12.16', {'q109/run/out': B + '/q109/run/out', 'q109/logs': B + '/q109/logs', 'q111/logs': B + '/q111/logs'}),
        ('3.13.5', {'q109/run/out': B + '/q112/r109/run/out', 'q109/logs': B + '/q112/r109/logs', 'q111/logs': B + '/q112/r111/logs'})]
SKIP = ('cl7_', 'cl7sum109', 'compare109', 'rc_cl7', 'pairmiss', 'compare111', 'standin', 'runlong.nohup', 'run111.nohup', '.keep')
VER = re.compile(r'3\.1[2-9]\.\d+')
PATH = re.compile(r'/(?:workspace|home|tmp)/[^\s\'")|]*?/(q109|q111|q029|r109|r111)/')
PMAP = {'r109': 'q109', 'r111': 'q111'}
TIMEKEYS = re.compile(r'(wall[_ =]?s?["\']?\s*[:=]?\s*[0-9.]+s?|"wall_s": [0-9.]+)')
def H(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def norm_line(s):
    s = VER.sub('PYVER', s); s = PATH.sub(lambda m: 'TREE/%s/' % PMAP.get(m.group(1), m.group(1)), s); s = TIMEKEYS.sub('wall=#', s)
    return s
def fields(line):
    return line.split('\t') if '\t' in line else re.split(r'(\s\|\s|;\s?|,\s)', line)
def is_time_field(h, a, b):
    if h and re.search(r'(^|[^a-z])(sec|secs|E1s|E2s|time_s|wall|s)$', h): return True
    return bool(re.fullmatch(r'[0-9]+\.[0-9]+', a) and re.fullmatch(r'[0-9]+\.[0-9]+', b))
def classify(fname, ta, tb):
    la, lb = ta.splitlines(), tb.splitlines()
    if fname.startswith('rc'):
        na = sorted(TIMEKEYS.sub('wall=#', x) for x in la); nb = sorted(TIMEKEYS.sub('wall=#', x) for x in lb)
        if na == nb: return {'order': 1}, []
        sa, sb = set(na), set(nb)
        return {'RESULT' if (sa - sb) else 'extra-lines': 1}, ['only ref: %s' % x for x in sorted(sa - sb)] + ['only rerun: %s' % x for x in sorted(sb - sa)]
    if fname == 'OUT.sha256' and sorted(la) == sorted(lb):
        return {'order (sha256sum line order: ls|sort collation differs by locale)': 1}, []
    cls, res = {}, []
    hdr = None
    if len(la) != len(lb): cls['RESULT'] = 1; res.append('line count ref %d rerun %d' % (len(la), len(lb)))
    for i, (x, y) in enumerate(zip(la, lb)):
        if x.startswith('case\t') or x.startswith('site\t') or x.startswith('src\t'): hdr = x.split('\t')
        if x == y: continue
        fx, fy = fields(x), fields(y)
        if len(fx) != len(fy):
            if norm_line(x) == norm_line(y): cls['version/path/time'] = 1; continue
            cls['RESULT'] = 1; res.append('L%d ref: %s\n      rerun: %s' % (i + 1, x[:300], y[:300])); continue
        for j, (a, b) in enumerate(zip(fx, fy)):
            if a == b: continue
            h = hdr[j] if hdr and '\t' in x and j < len(hdr) else ''
            if VER.sub('V', a) == VER.sub('V', b) or '"python"' in a: cls['version'] = cls.get('version', 0) + 1
            elif PATH.sub(lambda m: 'P/%s/' % PMAP.get(m.group(1), m.group(1)), a) == PATH.sub(lambda m: 'P/%s/' % PMAP.get(m.group(1), m.group(1)), b): cls['path'] = cls.get('path', 0) + 1
            elif TIMEKEYS.sub('T', a) == TIMEKEYS.sub('T', b) or is_time_field(h, a, b): cls['time'] = cls.get('time', 0) + 1
            elif norm_line(a) == norm_line(b): cls['version/path/time'] = cls.get('version/path/time', 0) + 1
            else:
                cls['RESULT'] = cls.get('RESULT', 0) + 1; res.append('L%d field %d%s ref=%r rerun=%r' % (i + 1, j, ' (%s)' % h if h else '', a[:160], b[:160]))
    return cls, res
print('PT019-Q114 compare, rerun =', LABEL, TREE)
grand = {}
for ver, sets in REFS:
    tot = dict(files=0, identical=0, different=0, result_identical=0, result_diff=0, missing=0, extra=0)
    print('\n######## reference CPython', ver)
    for sub, ref in sets.items():
        print('==', sub, ':', ref, 'vs', os.path.join(TREE, sub))
        rr = os.path.join(TREE, sub)
        names = sorted(f for f in os.listdir(ref) if not os.path.isdir(os.path.join(ref, f)) and not f.startswith(SKIP))
        for f in names:
            pa, pb = os.path.join(ref, f), os.path.join(rr, f)
            tot['files'] += 1
            if not os.path.exists(pb): print('MISSING  ', f); tot['missing'] += 1; continue
            if H(pa) == H(pb): print('IDENTICAL', f); tot['identical'] += 1; tot['result_identical'] += 1; continue
            tot['different'] += 1
            cls, res = classify(f, open(pa, errors='replace').read(), open(pb, errors='replace').read())
            if 'RESULT' in cls:
                tot['result_diff'] += 1; print('DIFFERENT', f, '| RESULT FIELDS DIFFER', cls)
                for r in res[:30]: print('    ', r)
            else:
                tot['result_identical'] += 1; print('DIFFERENT', f, '| no result field differs; differing fields:', dict(sorted(cls.items())))
                for r in res[:6]: print('    ', r)
        extra = sorted(f for f in os.listdir(rr) if not os.path.isdir(os.path.join(rr, f)) and f not in names and not f.startswith(SKIP))
        for f in extra: print('EXTRA    ', f, '(no file of this name in the reference set)'); tot['extra'] += 1
    print('TOTAL vs', ver, tot); grand[ver] = tot
print('\nSUMMARY', json.dumps(grand))
