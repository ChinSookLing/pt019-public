"""PT019-Q078-A03 (from PT019-Q067-A03-v2 mkdeps): full dependency list with full SHA-256 (Hesper). Recomputes every hash now; baseline column = Q070-A00 §4."""
import hashlib, os, sys, platform
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cl7load as L
def h(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
Q = '/workspace/work/pt019/q029'; G = Q + '/g3'
BASE = {'f2a09e1251c71b2bb25f7f564521f0a5236eb08dd3c2d3a0cc2e2b8c5997a54a': 'Q070 §4 A49 selector v0.1 ZIP',
        '43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad': 'Q070 §4 A49 selector.py',
        'da69f1048267c0ef599d2507e74465b9a84372d579a20ad78b9e2974dbc28f46': 'Q070 §4 C45 reader/t7.py'}
rows = []
def add(group, role, path, manifest=None):
    got = h(path); b = BASE.get(got, '')
    st = 'RECORDED(no prior full SHA)' if manifest is None else ('MATCH' if got == manifest else 'MISMATCH')
    rows.append((group, role, path, got, manifest or '', st, b))
for k, m in L.MANIFEST.items():
    add('frozen-pkg', '%s package zip' % k, m['zip'], m['zip_sha'])
    for n, w in m['modules'].items(): add('frozen-pkg', '%s module %s.py' % (k, n), os.path.join(m['root'], n + '.py'), w)
    for n, w in m['data'].items(): add('frozen-pkg', '%s data %s (pinned, parser-consumed)' % (k, n), os.path.join(m['root'], n), w)
add('frozen-pkg', 'a49 SHA256SUMS', '/workspace/work/pt008/close1413/a49/SHA256SUMS', '7a77372a175f647b39cb51c40d46683ca51010e212421af91475c02f6ff7aacb')
add('frozen-pkg', 'c45 SHA256SUMS', '/workspace/work/pt008/close1413/c45/SHA256SUMS', 'fa95b3e682b59054829bbcffa310225d923c5147e2eb5865ff7f92edb2e5c0fb')
add('spec', 'preprint v1.0.1', '/workspace/work/pt008-archive/preprint/v1.0.1/PT008-TF6-TF7-PREPRINT-v1.0.1.md', '039734a2eed8b04615c7c53d034bcb4dcec0c4f285296e1f17a4fd08ee19af3c')
add('spec', 'RULING53 (F5-INT PROOF)', '/workspace/work/pt008/chair1206/RULING53-1154.md')
for f in ('PT019-Q040-A02.md', 'PT019-Q058-A02.md', 'PT019-Q062-A00.md', 'PT019-Q064-A04.md', 'PT019-Q065-A00.md', 'PT019-Q066-A02.md',
          'PT019-Q067-A03.txt', 'PT019-Q068-A04.md', 'PT019-Q069-A05.md'):
    add('ruling/review', f, os.path.join(Q, f))
add('ruling/review', 'PT019-Q070-A00.md (v2 ruling)', os.path.join(Q, 'PT019-Q070-A00.md'), '4b4352fa9473831253ee3acb8fdf3a456806ac3d9c5505ede8208fa3f26bc544')
add('ruling/review', 'PT019-Q073-A05.md (DeepSeek: sys.modules bypass)', os.path.join(Q, 'PT019-Q073-A05.md'))
add('ruling/review', 'PT019-Q075-A00.md (this revision\'s ruling, §4)', os.path.join(Q, 'PT019-Q075-A00.md'))
add('test-helper', 'A03-v2 cl7load.py v2 (N16 contrast only, pinned in neg.py)', G + '/q067v2/cl7load.py', '294b44dda2ab17559c885f6322fc7898ff126f67415ef0f200c49e1efe666cc7')
add('reference-log', 'g3/q067v2/reg/J-FB-ALL.out (v2 FB, compared count lines)', G + '/q067v2/reg/J-FB-ALL.out', '0ae7d0bcc7b1f16f93fb8b77162fa73233fde3f776dda2931f9b05e9abae7ea8')
add('input', 'PT019-Q040-A02.zip (sample7.out source)', os.path.join(Q, 'PT019-Q040-A02.zip'))
add('input', 'PT019-Q043-A02.zip (prof1.out source)', os.path.join(Q, 'PT019-Q043-A02.zip'))
add('input', 'sample7.out (unzipped by RERUN.sh, zip SHA256SUMS -c)', '/tmp/g3/PT019-Q040-A02/sample7.out')
add('input', 'prof1.out (unzipped by RERUN.sh, zip SHA256SUMS -c)', '/tmp/g3/PT019-Q043-A02/prof1.out')
add('test-helper', 'g3/reg/common.py (pinned in joint.py/probe.py)', G + '/reg/common.py', 'a92d794290aa90fb41ccdf5c135fe814cec9ee05e9ddd53c4cc48fa8f103bd7f')
add('test-helper', 'g3/reg/wcentre.py (pinned in joint.py/probe.py)', G + '/reg/wcentre.py', '2fbc355ae45541d0e2426b266ea2b42aae2e567cec3a7800581fde142c35fa1d')
add('test-helper', 'A03 cl7load.py v1 (N13 contrast only, pinned in neg.py)', G + '/q067/cl7load.py', '91a536176d90b43575fe01688cebd85f517b65dfb93868b84aa253ca01c555af')
for f in ('T3.out', 'T2k1.out', 'T2k2.out', 'T2k3.out', 'T5.out', 'T5b.out', 'T5c.out', 'T4.out'):
    add('reference-log', 'g3/reg/' + f + ' (cmp target)', G + '/reg/' + f)
for f in ('PROBE.tsv', 'ALPHA-MAX.out'):
    add('reference-log', 'g3/q067/reg/' + f + ' (cmp target)', G + '/q067/reg/' + f)
print('group\trole\tpath\tsha256_recomputed\tsha256_expected\tstatus\tQ070_§4_baseline')
for r in rows: print('\t'.join(r))
print('# python %s; %d rows; mismatches %d; Q070 §4 baseline rows found %d/3; RESULT TEST' %
      (platform.python_version(), len(rows), sum(r[5] == 'MISMATCH' for r in rows), sum(bool(r[6]) for r in rows)), file=sys.stderr)
