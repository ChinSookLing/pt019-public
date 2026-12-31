"""PT019-Q170-A02: build chain6_v9.py from chain6_v8.py (c54ee376...) by exact, asserted text replacements (each must match once).
usage: python3 -I mk_v9.py V8PATH V9PATH"""
import sys, hashlib
V8_SHA = 'c54ee37608a73ef8285758ae22bab20b8e80c9ed0e4ff3efcc01d17f8a773d50'
src = open(sys.argv[1], 'rb').read(); assert hashlib.sha256(src).hexdigest() == V8_SHA
s = src.decode('utf-8')

HEAD = '''"""PT019-Q170 (Opus, A02) chain6_v9.py = Q161 chain6_v8.py (c54ee376...) with the v9 batch approved in PT019-Q169-A00 sec 2.
TEST harness. Changes (no other logic changed; every change is listed in PT019-Q170-A02 sec 1 with its reason):
 (V1) umn_r: the in-plane line order uses the exact rational key (0, 0) if s*b == 0 else (1, -(s*a)/(s*b)) (angle order on
      [0, pi)) instead of math.atan2 on floats (Q165-A02 sec 3.6 FP-ORDER: float ties/misorder can make m parallel to a row).
 (V2) overflow-safe log formatting on the chain path: _fi (int -> text, never exceeds sys.get_int_max_str_digits()), _ff
      ('%.3g' of a rational, never OverflowError), _fl (float of a rational, +-inf beyond 2^1023).  Sites: ZR-fire log,
      zr_fail_ratio, ZR-fail log, rank-2 log.  Below the limits the text is byte-identical to v8 ('%d', '%.3g' % float(q)).
 (V3) __debug__ guard at import and at handle(): with assertions disabled (python -O, PYTHONOPTIMIZE, compile optimize >= 1)
      the module refuses to run (RuntimeError) instead of silently skipping the asserts the totality argument relies on.
The frozen umn.construct rank-2 float site (frozen umn.py L14) is NOT touched here (P5, Q169-A00 sec 2).
--- Q161 docstring follows ---
'''
assert s.startswith('"""PT019-Q161 (Hesper, A03) chain6_v8.py')
s = HEAD + s[3:]


def rep(old, new):
    global s
    assert s.count(old) == 1, ('match count', s.count(old), old[:80])
    s = s.replace(old, new)


# (V3a) module-level guard, before any frozen import
rep('''from math import gcd, floor, comb
HERE = os.path.dirname(os.path.abspath(__file__))''',
'''from math import gcd, floor, comb
if not __debug__:   # Q170 (V3): the totality argument (Q165/Q169) relies on every assert executing; refuse under -O
    raise RuntimeError('chain6_v9: assertions are disabled (python -O / PYTHONOPTIMIZE); refusing to run')
HERE = os.path.dirname(os.path.abspath(__file__))''')

# (V2) helpers, right after dot()
rep('''def dot(a, b): return sum(p * q for p, q in zip(a, b))
''',
'''def dot(a, b): return sum(p * q for p, q in zip(a, b))

def _fi(v):
    """Q170 (V2): '%d' % v, except when the decimal text would exceed the interpreter's int->str digit limit
    (sys.get_int_max_str_digits(), 0 = unlimited): then a bit-length tag.  bit_length <= 3(lim-1) => |v| < 8^(lim-1) < 10^(lim-1)."""
    lim = sys.get_int_max_str_digits() if hasattr(sys, 'get_int_max_str_digits') else 0
    if lim == 0 or abs(v).bit_length() <= 3 * (lim - 1): return '%d' % v
    return '<int %s%d bits>' % ('-' if v < 0 else '', abs(v).bit_length())

def _ff(q, spec='%.3g'):
    """Q170 (V2): spec % float(q) for a rational q, except when |q| may reach 2^1023 (float(q) could raise OverflowError):
    then an exponent tag.  e = bitlen(num) - bitlen(den) <= 1022 => |q| < 2^(e+1) <= 2^1023."""
    q = F(q); e = abs(q.numerator).bit_length() - q.denominator.bit_length()
    if e <= 1022: return spec % float(q)
    return '<%s2^%d..2^%d>' % ('-' if q < 0 else '', e - 1, e + 1)

def _fl(q):
    """Q170 (V2): float(q), or +-inf when |q| may reach 2^1023 (same test as _ff); never raises."""
    q = F(q); e = abs(q.numerator).bit_length() - q.denominator.bit_length()
    if e <= 1022: return float(q)
    return math.inf if q.numerator > 0 else -math.inf
''')

# (V1) exact key at v8 L266
rep('''        reps.append((math.atan2(float(s * b), float(s * a)), k, s, (s * a, s * b)))''',
'''        key = (0, F(0)) if s * b == 0 else (1, -(s * a) / (s * b))   # Q170 (V1): exact order on [0, pi); was math.atan2 on floats
        reps.append((key, k, s, (s * a, s * b)))''')

# (V2) v8 L491
rep('''            log.append('rank %d: ZR readout fired (dist %.3g < rho=1/%d), t=%d/%d' % (r, float(dist), rho.denominator, t.numerator, t.denominator))''',
'''            log.append('rank %d: ZR readout fired (dist %s < rho=1/%s), t=%s/%s' % (r, _ff(dist), _fi(rho.denominator), _fi(t.numerator), _fi(t.denominator)))''')

# (V2) v8 L493
rep('''        STATS['zr_fail'] += 1; STATS['zr_fail_ratio'].append(float(rho * sum(map(abs, b1))))''',
'''        STATS['zr_fail'] += 1; STATS['zr_fail_ratio'].append(_fl(rho * sum(map(abs, b1))))''')

# (V2) v8 L496-499
rep('''            log.append('rank %d: UMN-r rho=1/%d (tau=%d); ZR failed (dist %.3g); shortest reduced relation |b1|_inf=%d, rho|b1|_1=%.3g; '
                       'FAILCHK rel=%d basis(signed cond)=%d bound(%s)=%d'
                       % (r, rho.denominator, tau, float(dist), h1, float(rho * sum(map(abs, b1))), fc['rel'], fc['basis_signed'],
                          fc['bound_txt'], fc['bound']))''',
'''            log.append('rank %d: UMN-r rho=1/%s (tau=%d); ZR failed (dist %s); shortest reduced relation |b1|_inf=%s, rho|b1|_1=%s; '
                       'FAILCHK rel=%d basis(signed cond)=%d bound(%s)=%d'
                       % (r, _fi(rho.denominator), tau, _ff(dist), _fi(h1), _ff(rho * sum(map(abs, b1))), fc['rel'], fc['basis_signed'],
                          fc['bound_txt'], fc['bound']))''')

# (V2) v8 L525 rank-2 log (reachable on every dim L = 1, 2, 3 input; a_, D_, |x|_1 grow with u)
rep('''    log.append('rank 2: %s witness %d/%d (L=%d |x|_1=%d 15L=%d)' % (how, a_, D_, L, abs(x[0]) + abs(x[1]), 15 * L))''',
'''    log.append('rank 2: %s witness %s/%s (L=%s |x|_1=%s 15L=%s)' % (how, _fi(a_), _fi(D_), _fi(L), _fi(abs(x[0]) + abs(x[1])), _fi(15 * L)))''')

# (V3b) entry guard in handle
rep('''def handle(u, cl):
    lv = cl['lifts']; d = cl['dimL']; log = []''',
'''def handle(u, cl):
    if not __debug__: raise RuntimeError('chain6_v9.handle: assertions are disabled (-O); refused')   # Q170 (V3)
    lv = cl['lifts']; d = cl['dimL']; log = []''')

open(sys.argv[2], 'w').write(s)
print('v9 written:', sys.argv[2], hashlib.sha256(s.encode('utf-8')).hexdigest())
