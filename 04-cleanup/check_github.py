"""PT019: check which Project docs (listed in PT019-GITHUB-CHECKLIST.tsv) exist, by file name, in local clones of the archive repos.
usage: python3 check_github.py PT019-GITHUB-CHECKLIST.tsv REPO_DIR [REPO_DIR ...] > result.tsv
Matching: case-insensitive file name, with or without the .md suffix, anywhere in the repos (.git is skipped).
Output (TSV on stdout): group, project_path, FOUND/MISSING, found paths (';'-separated), sha256 of each found file.
A per-group summary goes to stderr.  A name match is not a content match: compare contents separately if needed."""
import sys, os, hashlib, collections
lst, repos = sys.argv[1], sys.argv[2:]
if not repos: sys.exit(__doc__)
index = collections.defaultdict(list)
for r in repos:
    for root, dirs, files in os.walk(r):
        dirs[:] = [d for d in dirs if d != '.git']
        for f in files:
            p = os.path.join(root, f); k = f.lower()
            index[k].append(p)
            if k.endswith('.md'): index[k[:-3]].append(p)
rows = [l.rstrip('\n').split('\t') for l in open(lst, encoding='utf-8')][1:]
summ = collections.Counter(); print('group\tproject_path\tresult\tgithub_paths\tsha256')
for row in rows:
    g, path = row[0], row[1]; name = os.path.basename(path).lower()
    hits = sorted(set(index.get(name, []) + index.get(name[:-3] if name.endswith('.md') else name, [])))
    shas = [hashlib.sha256(open(h, 'rb').read()).hexdigest() for h in hits]
    res = 'FOUND' if hits else 'MISSING'; summ[(g, res)] += 1
    print('%s\t%s\t%s\t%s\t%s' % (g, path, res, ';'.join(hits), ';'.join(shas)))
for g in sorted({k[0] for k in summ}):
    print('%s: FOUND %d, MISSING %d' % (g, summ[(g, 'FOUND')], summ[(g, 'MISSING')]), file=sys.stderr)
print('TOTAL: FOUND %d, MISSING %d' % (sum(v for k, v in summ.items() if k[1] == 'FOUND'), sum(v for k, v in summ.items() if k[1] == 'MISSING')), file=sys.stderr)
