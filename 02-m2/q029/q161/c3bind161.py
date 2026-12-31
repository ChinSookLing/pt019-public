"""PT019-Q161 (Hesper, A03) c3bind161.py -- 6.7 C1 regression on chain6_v8 (Q124 q124prof C3bind method, re-pointed).
sys.monitoring LINE event on chain6_v8._chain L518 only (first line after the local C3 descent L509-517): on that frame,
(i) frozen zrd4.failure_ok (L83) on (r+1, rho, b1) -- the L146 guard, which chain6_v8 L508-509 has already asserted;
(ii) frozen zrd4.chain_noscan L149-155 text read from the frozen file, dedented, exec'd on (b1, r+1, A_old, u);
compare A, x, r with the local result.  Frozen files read only.  usage: python3 -I -B c3bind161.py OUTPREFIX ARGS..."""
import sys, os, io, contextlib, runpy, math, textwrap, json, collections
sys.dont_write_bytecode = True
RUN = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'run'); V8 = os.path.realpath(os.path.join(RUN, 'chain6_v8.py'))
LINE = 518
MON = sys.monitoring; TID = MON.PROFILER_ID; MON.use_tool_id(TID, 'q161c3'); E = MON.events
REC = []; CHK = collections.Counter(); BUSY = [False]; DONE = set()
def ps(code, off):
    if code.co_filename != V8 or code.co_name != '_chain': return MON.DISABLE
    if code not in DONE: DONE.add(code); MON.set_local_events(TID, code, E.LINE)
    return MON.DISABLE
def ln(code, line):
    if BUSY[0]: return
    if line != LINE: return MON.DISABLE
    BUSY[0] = True
    try:
        L = sys._getframe(1).f_locals; Z = sys.modules['zrd4']; r = L['r'] + 1; b1 = list(L['b1'])
        ok146, ratio = Z.failure_ok(r, L['rho'], b1)
        src = open(Z.__file__).read().split('\n'); seg = textwrap.dedent('\n'.join(src[148:155]))
        ns = dict(gcd=math.gcd, M=Z.M, C=Z.C, b1=b1, r=r, A=[list(rw) for rw in L['A_old']], u=L['u'])
        try: exec(compile(seg, '<zrd4-L149-155>', 'exec'), ns); err = ''
        except AssertionError: err = 'assert'
        same = (not err and [list(rw) for rw in ns['A']] == [list(rw) for rw in L['A']] and list(ns['x']) == list(L['x']) and ns['r'] == L['r'])
        g = 0
        for z in b1: g = math.gcd(g, z)
        REC.append(dict(r=r, L146=int(ok146), ratio=float(ratio), seg_ok=int(not err), same=int(same), b1_prim=int(g == 1),
                        c_eq_b1=int(list(L['c']) == b1), u=','.join(map(str, L['u']))))
        CHK['total'] += 1; CHK['same'] += same; CHK['L146'] += ok146; CHK['c_eq_b1'] += int(list(L['c']) == b1)
    finally: BUSY[0] = False
MON.register_callback(TID, E.PY_START, ps); MON.register_callback(TID, E.LINE, ln); MON.set_events(TID, E.PY_START)
pre = sys.argv[1]; sys.path.insert(0, RUN); sys.argv = [V8] + sys.argv[2:]; buf = io.StringIO()
with contextlib.redirect_stdout(buf): runpy.run_path(V8, run_name='__main__')
MON.set_events(TID, 0)
open(pre + '.out', 'w').write(buf.getvalue())
with open(pre + '.c3.jsonl', 'w') as f:
    for x in REC: f.write(json.dumps(x, sort_keys=True) + '\n')
print('C3BIND %s: descents %d; frozen L149-155 same A,x,r %d; L146 failure_ok %d; c == b1 %d; max L146 ratio %.4f'
      % (' '.join(sys.argv[1:]), CHK['total'], CHK['same'], CHK['L146'], CHK['c_eq_b1'], max([x['ratio'] for x in REC] + [0])))
