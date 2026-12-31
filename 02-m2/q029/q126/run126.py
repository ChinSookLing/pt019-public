"""PT019-Q126 (Hesper, A03) run126.py -- TEST driver for cl7chain_v2 (7.12 = R7 via plane7, C45 runtime fallback removed).
usage: python3 -I run126.py MODE SEED N OUTPREFIX      MODE in chain | stress | edge | w6 (same modes/args as Q111 run111.py)
Same outputs as run111 (OUTPREFIX.out / .calls.tsv / .stats) plus
  OUTPREFIX.r7.tsv     every d4cl7.witness call: u, A, x, R7 (a,D), closed acceptance 7 min >= D (recomputed here), N6,
                       per-x comparisons (plane7.read_counted) vs 31 N6 + 33, witness_scan_reference (a,D) (contrast only)
  OUTPREFIX.cg.json    sys.monitoring PY_START call graph: exact call counts for every C45 code object (reader root) and for
                       cl7bind.c45_fallback / cl7load CL7.c45_read, split LOAD (before the mode runs) / RUN; every other code
                       object counted once then DISABLEd (reachable-function set). Monitoring is installed BEFORE the binding import.
witness outcomes are wrapped passively: ok / None (R7NoClosedTime) / R7DomainError / other exception are counted apart and re-raised."""
import sys, os, time, io, contextlib, platform, collections, json, traceback
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
C45ROOT = os.path.realpath('/workspace/work/pt019/q109/run/ext/c45/reader')
CLOAD = os.path.realpath('/workspace/work/pt019/q109/run/cl7')
CALLS = collections.Counter(); PHASE = ['LOAD']; SEEN = {}
_M = sys.monitoring; _M.use_tool_id(_M.PROFILER_ID, 'q126mon')
def _ps(code, off):
    f = os.path.realpath(code.co_filename)
    key = (f, code.co_firstlineno, code.co_qualname)
    if f.startswith(C45ROOT + os.sep) or code.co_name in ('c45_fallback', 'c45_read'):
        CALLS[(PHASE[0],) + key] += 1; return None
    SEEN.setdefault(key, PHASE[0]); return _M.DISABLE
_M.register_callback(_M.PROFILER_ID, _M.events.PY_START, _ps); _M.set_events(_M.PROFILER_ID, _M.events.PY_START)
sys.path.insert(0, os.path.join(HERE, 'cl7chain_v2'))
mode, seed, n, pre = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
import cl7bind as CLB, g2cl7 as G, threefcl7 as T, d4cl7 as D4, plane7 as P7
assert G.threef is T and G.d4 is D4 and T.d4 is D4 and G.CLB is CLB and T.CLB is CLB and D4.CLB is CLB and D4.P7 is P7
assert os.path.dirname(os.path.realpath(D4.__file__)) == os.path.join(HERE, 'cl7chain_v2')
EXTRA = collections.Counter(); EXC = []; R7ROWS = []; PREPT = {}
_fp = P7.family_prep
def fp(A):
    k = tuple(tuple(r) for r in A)
    if k in P7._CACHE: return _fp(A)
    t = time.time(); r = _fp(A); PREPT[k] = (time.time() - t, len(r)); return r
P7.family_prep = fp
_wit = D4.witness
def wit(u, A, x):
    EXTRA['d4.witness.calls'] += 1
    try:
        a, D = _wit(u, A, x)
    except D4.R7NoClosedTime:
        EXTRA['r7.None'] += 1; R7ROWS.append((u, A, x, 'None')); raise
    except P7.R7DomainError as e:
        EXTRA['r7.DomainError'] += 1; R7ROWS.append((u, A, x, 'DomainError:' + str(e))); raise
    except Exception as e:
        EXTRA['r7.other_exc.' + type(e).__name__] += 1; R7ROWS.append((u, A, x, 'EXC:' + repr(e)[:200])); raise
    acc = 0 < a < D and all(7 * min(a * v % D, D - a * v % D) >= D for v in u)
    tab = P7._CACHE[tuple(tuple(r) for r in A)]; t2, comps = P7.read_counted(tab, tuple(x)); N6 = len(tab)
    assert t2 is not None and (t2.numerator, t2.denominator) == (a, D)
    ref = D4.witness_scan_reference(u)
    EXTRA['r7.ok'] += 1; EXTRA['r7.closed_accept'] += acc; EXTRA['r7.same_as_scan'] += (ref == (a, D))
    EXTRA['r7.comps_le_bound'] += comps <= 31 * N6 + 33
    R7ROWS.append((u, A, x, 'ok', a, D, acc, N6, comps, 31 * N6 + 33, ref))
    return a, D
D4.witness = wit
_cert = T.certify
def cert(u, A, x):
    r = _cert(u, A, x); EXTRA['certify.route.' + r[0]] += 1; return r
T.certify = cert
if mode == 'chain':
    _cz = G.chain_zr
    def cz(u, A, x, log):
        try: return _cz(u, A, x, log)
        except Exception as e:
            EXC.append((u, type(e).__name__, repr(e)[:300], traceback.format_exc()[-1500:])); log.append('EXC %s' % type(e).__name__)
            return 0, 0, 'EXC'
    G.chain_zr = cz
buf = io.StringIO(); t0 = time.time(); PHASE[0] = 'RUN'
with contextlib.redirect_stdout(buf):
    {'chain': G.mode_chain, 'stress': G.mode_stress, 'edge': G.mode_edge, 'w6': G.mode_w6}[mode](seed, n)
PHASE[0] = 'END'; wall = time.time() - t0
open(pre + '.out', 'w').write(buf.getvalue())
with open(pre + '.calls.tsv', 'w') as f:
    f.write('# %s\n' % CLB.BIND); f.write('site\tinput\tbranch_or_route\ttime\n')
    for r in CLB.REC: f.write('\t'.join(r) + '\n')
with open(pre + '.r7.tsv', 'w') as f:
    f.write('u\tA\tx\tstatus\ta\tD\tclosed_7min_ge_D\tN6\tcomps\tbound_31N6_33\tscan_ref\n')
    for r in R7ROWS: f.write('\t'.join(map(str, r)) + '\n')
r7ok = [r for r in R7ROWS if r[3] == 'ok']
r7 = dict(calls=len(R7ROWS), ok=len(r7ok), none=EXTRA['r7.None'], domain_error=EXTRA['r7.DomainError'],
          closed_accept=EXTRA['r7.closed_accept'], same_as_scan=EXTRA['r7.same_as_scan'], diff_from_scan=len(r7ok) - EXTRA['r7.same_as_scan'],
          comps_le_bound=EXTRA['r7.comps_le_bound'], max_comps=max((r[8] for r in r7ok), default=0),
          max_ratio=max((r[8] / r[9] for r in r7ok), default=0), max_N6=max((r[7] for r in r7ok), default=0),
          max_D_bits=max((r[5].bit_length() for r in r7ok), default=0), families=len(PREPT),
          prep_s_total=round(sum(v[0] for v in PREPT.values()), 2), prep_s_max=round(max((v[0] for v in PREPT.values()), default=0), 3))
c45 = {'%s %s:%d %s' % (k[0], os.path.relpath(k[1], '/workspace/work/pt019'), k[2], k[3]): v for k, v in sorted(CALLS.items())}
c45_run = sum(v for k, v in CALLS.items() if k[0] == 'RUN'); t7read_run = sum(v for k, v in CALLS.items() if k[0] == 'RUN' and k[3] == 'read' and k[1].endswith('/t7.py'))
json.dump(dict(c45_code_calls=c45, c45_run_calls=c45_run, t7_read_run_calls=t7read_run,
               reachable={'%s:%d %s' % (os.path.relpath(k[0], '/workspace/work/pt019') if k[0].startswith('/workspace') else k[0], k[1], k[2]): ph
                          for k, ph in sorted(SEEN.items()) if not k[0].startswith('<') and '/lib/python' not in k[0]}),
          open(pre + '.cg.json', 'w'), indent=1)
st = dict(mode=mode, seed=seed, n=n, wall_s=round(wall, 1), python=platform.python_version(), recursionlimit=sys.getrecursionlimit(),
          bind=CLB.BIND, counters=dict(sorted(CLB.CNT.items())), extra=dict(sorted(EXTRA.items())), max_input=dict(CLB.MAXIN),
          r7=r7, c45_run_calls=c45_run, t7_read_run_calls=t7read_run, chain_exceptions=len(EXC), exc=EXC[:20])
open(pre + '.stats', 'w').write(json.dumps(st, indent=1, default=str) + '\n')
sys.stderr.write('done %s %d %d wall %.0fs exc %d r7 %s c45run %d\n' % (mode, seed, n, wall, len(EXC), r7, c45_run))
