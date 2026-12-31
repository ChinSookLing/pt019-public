"""PT019-Q141 (Hesper, A03) dir141.py -- DIRECTED samples for int_kernel edges not (or rarely) triggered by the natural
chain runs. Every call goes through the frozen function (q052 m2_first for the CL6 entry, q058 g7 for the CL7 entry) and the
ik141 instrumented copy (identical output asserted, Q133 sec 1 bounds asserted with conservative rounding).
usage: python3 -I -B dir141.py SEED CAP_S      -> logs/dir.ik.jsonl  (label = directed category)
Categories (label 'dir:<cat>'):
  zero      zero active rows: an all-zero row, a dependent row (sum / multiple of earlier rows), duplicate row, k > m rows
            (loop exits at pc >= m), the all-zero matrix (R = 0), a zero row first
  signed    signed pivots: negative initial pivot, mixed signs, min-|.| entry negative, alternating Fibonacci rows, +-1 rows
  tierH     max allowed rank / height tier of the chain entries: CL6 m = 5 rows in the lift box |h|_inf <= 19 (B = 5),
            k = 1..4 (R up to 4 = full basis_rows size) and k = 5 (R = 5, empty kernel, beyond chain use);
            CL7 m = 6, |h|_inf <= 24 (B = 5), k = 1..5 (R up to 5) and k = 6 (R = 6, beyond chain use);
            plus full B = 5 range +-31
  tier1     single-row tier: m = 2..6 relation vectors x up to B = 40 bits (natural maximum is reported separately)
  adv       adversarial hill climb on U bit length at each (entry, k, m, B) tier above (time-capped)"""
import sys, os, random, time, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import importlib.util, hashlib
import ik141


def load(name, path, sha):
    assert hashlib.sha256(open(path, 'rb').read()).hexdigest() == sha, path
    spec = importlib.util.spec_from_file_location(name, path); mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, os.path.dirname(path)); spec.loader.exec_module(mod); return mod


M6 = load('m2_first_q052', '/workspace/work/pt019/q109/run/frozen/q052/m2_first.py',
          'ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39')
G7 = load('g7_q058', '/workspace/work/pt019/q029/q099/frozen/q058/g7.py',
          'da32a0a335ac85c0a1edcb359d5aa8f790ea88025c9e4086da124216fd2730fa')
ENT = {'CL6': (M6.int_kernel, 'm2_first.int_kernel', 5, 19), 'CL7': (G7.int_kernel, 'g7.int_kernel', 6, 24)}
seed, cap = int(sys.argv[1]), float(sys.argv[2]); rng = random.Random(seed); t0 = time.time()
fh = open(os.path.join(HERE, 'logs', 'dir.ik.jsonl'), 'w'); N = {}


ADV = {}


def run(ent, rows, m, cat, write=True):
    f, name, _, _ = ENT[ent]
    out = f([list(r) for r in rows], m)
    d = ik141.check_call([list(r) for r in rows], m, out, name, 'directed', 'dir:' + cat)
    d['up'] = ent; N[cat] = N.get(cat, 0) + 1
    if write: fh.write(json.dumps(d) + '\n')
    else:    # adversarial calls: checked, aggregated per tier (min slack), not written one by one
        key = '%s k=%d m=%d R=%d B=%d' % (ent, d['k'], m, d['R'], d['B']); a = ADV.setdefault(key, dict(n=0, bitsU=0, bitsA=0, minslackU=10**9, minslackA=10**9, bU=d['bU'], bA=d['bA']))
        a['n'] += 1; a['bitsU'] = max(a['bitsU'], d['bitsU']); a['bitsA'] = max(a['bitsA'], d['bitsA'])
        a['minslackU'] = min(a['minslackU'], d['slackU']); a['minslackA'] = min(a['minslackA'], d['slackA'])
    return d


def fib(n):
    a, b = 0, 1
    for _ in range(n): a, b = b, a + b
    return a


def rnd(m, h, p0=0.0):
    return [0 if rng.random() < p0 else rng.randint(-h, h) for _ in range(m)]


for ent, (f, name, m, h) in ENT.items():
    # ---- zero active rows
    for _ in range(200):
        k = rng.randint(2, m - 1); rows = [rnd(m, h) for _ in range(k)]
        kind = rng.randrange(6)
        if kind == 0: rows[rng.randrange(k)] = [0] * m
        elif kind == 1: rows.append([a + b for a, b in zip(rows[0], rows[-1])])
        elif kind == 2: rows.append([rng.choice([-3, -2, 2, 3]) * a for a in rows[rng.randrange(k)]])
        elif kind == 3: rows.append(list(rows[rng.randrange(k)]))
        elif kind == 4: rows = [[0] * m] + rows
        else: rows = rows + [rnd(m, h) for _ in range(m + 2 - k)]      # k > m: pc reaches m, loop breaks
        run(ent, rows, m, 'zero')
    for k in range(1, m + 2): run(ent, [[0] * m for _ in range(k)], m, 'zero')   # R = 0
    # ---- signed pivots
    for _ in range(200):
        k = rng.randint(1, m - 1); rows = [rnd(m, h) for _ in range(k)]
        kind = rng.randrange(4)
        if kind == 0:   # min-|.| entry of row 0 negative
            j = rng.randrange(m); rows[0] = [v if v else 1 for v in rows[0]]; rows[0][j] = -1
        elif kind == 1: rows = [[-abs(v) for v in r] for r in rows]
        elif kind == 2:
            n_ = rng.randint(5, 25); rows[0] = [fib(n_ + c) * (-1) ** c for c in range(m)]
        else: rows = [[rng.choice([-1, 0, 1]) for _ in range(m)] for _ in range(k)]
        run(ent, rows, m, 'signed')
    # ---- max rank / height tier
    for k in range(1, m + 2):
        for _ in range(150):
            rows = [[rng.choice([-h, h]) if rng.random() < 0.5 else rng.randint(-h, h) for _ in range(m)] for _ in range(k)]
            run(ent, rows, m, 'tierH' + ('-beyond' if k >= m else ''))
            rows = [rnd(m, 31) for _ in range(k)]
            run(ent, rows, m, 'tierH31' + ('-beyond' if k >= m else ''))
    # ---- single-row tier, large B
    for _ in range(300):
        mm = rng.randint(2, 6); B = rng.choice([8, 16, 21, 30, 40])
        row = [rng.choice([-1, 1]) * rng.randint(1, 2 ** B - 1) for _ in range(mm)]
        run(ent, [row], mm, 'tier1')
# ---- adversarial hill climb on U bits (time-capped)
tiers = [(ent, k, ENT[ent][2], hh) for ent in ENT for k in range(2, ENT[ent][2] + 1) for hh in (ENT[ent][3],)]
per = max(5.0, (cap - (time.time() - t0)) / len(tiers))
best = {}
for ent, k, m, h in tiers:
    tt = time.time(); cur = [rnd(m, h) for _ in range(k)]; cb = run(ent, cur, m, 'adv', False)['bitsU']
    while time.time() - tt < per:
        new = [list(r) for r in cur]; i = rng.randrange(k); j = rng.randrange(m); new[i][j] = rng.randint(-h, h)
        b = run(ent, new, m, 'adv', False)['bitsU']
        if b >= cb: cur, cb = new, b
    best['%s k=%d m=%d h=%d' % (ent, k, m, h)] = (cb, cur); run(ent, cur, m, 'adv-best')
fh.close()
json.dump(dict(seed=seed, cap=cap, wall=round(time.time() - t0, 1), counts=N, adv_best=best, adv_tiers=ADV),
          open(os.path.join(HERE, 'logs', 'dir.summary.json'), 'w'), indent=1)
print('dir141 seed=%d calls=%s wall=%.0fs VIOLATIONS 0' % (seed, N, time.time() - t0))
