# PT019-Q109: builds chain6_v6.py from Q101 chain6_v5.py (dbc1e002...) by exact text replacements; every other line unchanged.
# Only change: the A49-T01 package that cl7load loads is the poly45 v2 package (PT019-Q109-A49-T01-selector-v0.1-poly45v2.zip,
# built by mk_a49v2pkg.py), with the MANIFEST pins for that package re-set IN MEMORY (cl7load.py v3.1 file unchanged).
import hashlib
src = open('base_chain6_v5.py').read()
assert hashlib.sha256(src.encode()).hexdigest() == 'dbc1e0022ed6bb06d74770e8d5397cc3063597bc8e6d412ad1b96c6a08e35b86'
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:60], src.count(old)); src = src.replace(old, new)
HEAD = '''"""PT019-Q109 (Hesper, A03) chain6_v6.py = Q101 chain6_v5.py (dbc1e002...) with the A49-T01 call rebound to poly45 v2
(GPT Q090-A00 sec 3, Q106-A00 sec 3, Q108-A00: I4 engineering rebind). TEST harness. Single change:
 the A49-T01 package loaded by cl7load v3.1 (7272416b..., file unchanged) is PT019-Q109-A49-T01-selector-v0.1-poly45v2.zip
 (a67b381d...): selector.py 43310791..., lattice.py da729a71..., finite.json ac9e2b95... byte-identical to the frozen v0.1
 zip f2a09e12...; poly45.py = Q093 a49v2 a9ce1a4c... (iterative egcd). MANIFEST['a49'] zip_sha and the poly45 pin are
 re-set in memory only; cl7load still verifies full SHA + zip member + AST gate + capability proxies before any byte runs.
 After load: asserts selector.rule is poly45.rule and the loaded poly45 file is a9ce1a4c... (line to stderr only, so stdout
 stays comparable byte for byte with chain6_v5).  Everything else (ZR basis, F5-INT adapter, A49 endpoint wrapper
 certify2 -> CL.a49_select, random streams, outputs) is unchanged.
--- Q101 docstring follows ---
'''
rep('"""PT019-Q101 (Hesper, A03) chain6_v5.py', HEAD + 'PT019-Q101 (Hesper, A03) chain6_v5.py')
rep("""_RELOC = {'a49': (_RP(os.path.join(HERE, 'ext', 'a49')), _RP(os.path.join(HERE, 'zips', 'PT008-TF-R002-A49-T01-selector-v0.1-7a1392b09fb9.zip'))),""",
    """_RELOC = {'a49': (_RP(os.path.join(HERE, 'ext', 'a49v2')), _RP(os.path.join(HERE, 'zips', 'PT019-Q109-A49-T01-selector-v0.1-poly45v2.zip'))),""")
rep("""    cl7load.MANIFEST[_k]['root'] = _root; cl7load.MANIFEST[_k]['zip'] = _zip
CL = cl7load.CL7(with_f5=True)""",
"""    cl7load.MANIFEST[_k]['root'] = _root; cl7load.MANIFEST[_k]['zip'] = _zip
A49V1_POLY45 = '22fa89404ad921f103ef947bcfbf586f674f4f29315d3fa41eb7f74a73f946b0'   # Q109: frozen recursive egcd (Q090 COUNTEREXAMPLE)
A49V2_POLY45 = 'a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e'   # Q109: poly45 v2 (Q093 a49v2, Q108-A00)
A49V2_ZIP = 'a67b381d087f3cf3ea6fbede520390f6fdd0c45fff6e956de06cd4507ab7bff6'
assert cl7load.MANIFEST['a49']['modules']['poly45'] == A49V1_POLY45
cl7load.MANIFEST['a49']['zip_sha'] = A49V2_ZIP
cl7load.MANIFEST['a49']['modules'] = dict(cl7load.MANIFEST['a49']['modules'], poly45=A49V2_POLY45)
CL = cl7load.CL7(with_f5=True)
_P45 = CL.p['a49'].mods['poly45']
assert CL.p['a49'].mods['selector'].__dict__['rule'] is _P45.rule and CL.a49 is CL.p['a49'].mods['selector']
assert _sha(_P45.__file__) == A49V2_POLY45 and CL.p['a49'].src['poly45'].count(b'egcd(') == 2   # def + call in rule only
sys.stderr.write('Q109 A49 BIND poly45 v2 %s from %s (zip %s)\\n' % (A49V2_POLY45, _P45.__file__, A49V2_ZIP))""")
open('chain6_v6.py', 'w').write(src)
print(hashlib.sha256(src.encode()).hexdigest())
