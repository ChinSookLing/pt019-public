"""PT019-Q141 (Hesper, A03) drive141.py -- run a CURRENT chain unchanged with its int_kernel entries wrapped by ik141.
usage: python3 -I -B drive141.py cl6v7 LABEL ARGS.. -> chain6_v7.py ARGS (q137/run tree, frozen/q052 m2_first)  [CL6 primary]
       python3 -I -B drive141.py cl6 LABEL ARGS..   -> chain6_v6.py ARGS (q109/run tree, frozen/q052 m2_first)  [cross-check]
       python3 -I -B drive141.py cl7 LABEL ARGS..   -> q132 run132.py ARGS (cl7chain_v4, frozen/q058 g7 + m2_first)
JSONL of every int_kernel call -> logs/LABEL.ik.jsonl ; frozen files only imported, never written."""
import sys, os, hashlib, runpy, json, time
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import ik141
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
which, label = sys.argv[1], sys.argv[2]; args = sys.argv[3:]
LOG = os.path.join(HERE, 'logs'); rec = ik141.Recorder(os.path.join(LOG, label + '.ik.jsonl'), label)
PIN = {}
if which in ('cl6', 'cl6v7'):
    RUN, CH, CHSHA = (('/workspace/work/pt019/q109/run', 'chain6_v6.py', '522794c91adcc124000bf704a5c71c872bbae99c9a6915b040bd538e1555aa0e')
                      if which == 'cl6' else
                      ('/workspace/work/pt019/q137/run', 'chain6_v7.py', '2a784d77a7cf390da4b2301120e4a5dd609e16beca05f5b81f6119aaac418828'))
    FROZ = os.path.join(RUN, 'frozen', 'q052')
    PIN[CH] = sha(os.path.join(RUN, CH)); PIN['m2_first.py'] = sha(os.path.join(FROZ, 'm2_first.py'))
    assert PIN[CH] == CHSHA
    assert PIN['m2_first.py'] == 'ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39'
    sys.path.insert(0, FROZ); import m2_first
    rec.wrap(m2_first, 'm2_first.int_kernel')
    target = os.path.join(RUN, CH); os.chdir(RUN)
else:
    Q132 = '/tmp/pt019a/02-m2/q029/q132'; Q058 = '/workspace/work/pt019/q029/q099/frozen/q058'
    for f in ('g7.py', 'm2_first.py'): PIN[f] = sha(os.path.join(Q058, f))
    assert PIN['g7.py'] == 'da32a0a335ac85c0a1edcb359d5aa8f790ea88025c9e4086da124216fd2730fa'
    assert PIN['m2_first.py'] == 'ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39'
    for f in sorted(os.listdir(os.path.join(Q132, 'cl7chain_v4'))):
        if f.endswith('.py'): PIN['cl7chain_v4/' + f] = sha(os.path.join(Q132, 'cl7chain_v4', f))
    PIN['run132.py'] = sha(os.path.join(Q132, 'run132.py'))
    sys.path.insert(0, Q058); import g7, m2_first
    rec.wrap(g7, 'g7.int_kernel'); rec.wrap(m2_first, 'm2_first.int_kernel')
    target = os.path.join(Q132, 'run132.py'); os.chdir(LOG)
json.dump(dict(label=label, which=which, args=args, pins=PIN), open(os.path.join(LOG, label + '.pins.json'), 'w'), indent=1)
sys.argv = [target] + args; t = time.time(); rc = 0
try:
    runpy.run_path(target, run_name='__main__')
except SystemExit as e:
    rc = e.code or 0
finally:
    rec.close()
    import m2_first as _m
    assert os.path.realpath(_m.__file__).endswith(('q052/m2_first.py', 'q058/m2_first.py'))
    print('Q141 %s: %d int_kernel calls checked, wall %.0fs, rc %s' % (label, rec.n, time.time() - t, rc), file=sys.stderr)
sys.exit(rc)
