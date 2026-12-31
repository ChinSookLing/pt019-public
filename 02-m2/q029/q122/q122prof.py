"""PT019-Q122 (Hesper, A03) q122prof.py -- dynamic call graph of the A49 selector (poly45 v2 package a67b381d..., loaded by
cl7load v3.1 from /workspace/work/pt019/q109/run/ext/a49v2) on the CL6 (Q109 chain6_v6 certify2 -> CL.a49_select) and
CL7 (Q111 cl7bind.a49_w6 / w6_time -> CL7.a49_select) natural runs. TEST harness, sandbox only; frozen files read, never edited.
sys.monitoring PROFILER tool, PY_START: every A49 code object is counted exactly (each invocation); any other code object is
counted once and then DISABLEd (near-native speed). Installed BEFORE the chain is imported, so A49 load-time code is recorded.
usage: python3 -I q122prof.py cl6 ARG... OUTPREFIX      (ARG = chain6_v6 argv, e.g. sample 49 12 | edge 2 20)
       python3 -I q122prof.py cl7 chain|stress|edge SEED N OUTPREFIX
writes OUTPREFIX.calls.json, OUTPREFIX.out (chain stdout + footer), OUTPREFIX.a49in.tsv (every A49 input with its branch)"""
import sys, os, json, time, collections, io, contextlib, runpy
sys.dont_write_bytecode = True
Q109 = '/workspace/work/pt019/q109'; Q111 = '/workspace/work/pt019/q111'
A49ROOT = os.path.realpath(os.path.join(Q109, 'run', 'ext', 'a49v2'))
CALLS = collections.Counter()
M = sys.monitoring; M.use_tool_id(M.PROFILER_ID, 'q122mon')
def _ps(code, off):
    CALLS[code] += 1
    if not os.path.realpath(code.co_filename).startswith(A49ROOT + os.sep): return M.DISABLE
M.register_callback(M.PROFILER_ID, M.events.PY_START, _ps); M.set_events(M.PROFILER_ID, M.events.PY_START)
def dump(pre):
    rows = [dict(file=c.co_filename, line=c.co_firstlineno, name=c.co_qualname, calls=n,
                 a49=os.path.realpath(c.co_filename).startswith(A49ROOT + os.sep)) for c, n in CALLS.items()]
    rows.sort(key=lambda r: (not r['a49'], r['file'], r['line'])); json.dump(rows, open(pre + '.calls.json', 'w'), indent=0)
lane, pre = sys.argv[1], sys.argv[-1]; t0 = time.time(); buf = io.StringIO()
if lane == 'cl6':
    args = sys.argv[2:-1]; os.environ['Q089_TSV'] = pre + '.a49raw.tsv'
    for k in ('Q092_F5TSV', 'Q095_FTSV', 'Q101_CHAIN'): os.environ[k] = pre + '.' + k.lower() + '.tsv'
    sys.path.insert(0, os.path.join(Q109, 'run')); sys.argv = [os.path.join(Q109, 'run', 'chain6_v6.py')] + args
    with contextlib.redirect_stdout(buf):
        g = runpy.run_path(sys.argv[0], run_name='__main__')
    M.set_events(M.PROFILER_ID, 0)
    with open(pre + '.a49in.tsv', 'w') as f:
        f.write('# site\tu\tbranch\n')
        for u, a, D, br in g['A49TAB']: f.write('cl6.certify2\t%s\t%s\n' % (','.join(map(str, u)), br))
    foot = 'A49 calls %d' % len(g['A49TAB'])
else:
    sub, seed, n = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    sys.path.insert(0, os.path.join(Q111, 'cl7chain'))
    import cl7bind as CLB, g2cl7 as G
    with contextlib.redirect_stdout(buf):
        {'chain': G.mode_chain, 'stress': G.mode_stress, 'edge': G.mode_edge}[sub](seed, n)
    M.set_events(M.PROFILER_ID, 0)
    with open(pre + '.a49in.tsv', 'w') as f:
        f.write('# site\tu\tbranch\n')
        for r in CLB.REC:
            if r[0] != 'c45': f.write('cl7.%s\t%s\t%s\n' % r[:3])
    foot = 'A49 calls %d; c45.calls %d; %s' % (sum(1 for r in CLB.REC if r[0] != 'c45'), CLB.CNT['c45.calls'], CLB.BIND)
open(pre + '.out', 'w').write(buf.getvalue() + '\n# %s; wall %.0fs\n' % (foot, time.time() - t0)); dump(pre)
