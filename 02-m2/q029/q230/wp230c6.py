"""PT019-Q230 (Hesper A03) wp230c6.py -- CL6 chain6_v10 (33ab17e7...) width probe for the GSO / LLL / Lagrange slots R2 (L522 ->
zrd4.relation_basis), B5 (L533 fail_check: signed_conditions / rel_valid / lll34 -> chain6_v10.gso L401) and B7 (L541 lll34, USE_ZR
False).  Imports chain6_v10.py as a module (its __main__ block does not run), as q223/wp/wprobe.py did; wrappers pass results through
unchanged; nothing is edited.  usage: python3.12 -I -B wp230c6.py RUNDIR/chain6_v10.py OUT.json MODE SEED PER  (MODE sample |
sample-signed); stdout = chain6_v10 stdout (deterministic)."""
import sys, os, json, importlib.util, hashlib
tgt = os.path.realpath(sys.argv[1]); out = sys.argv[2]; mode, seed, per = sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
assert sys.flags.optimize == 0 and hashlib.sha256(open(tgt, 'rb').read()).hexdigest() == \
    '33ab17e79e666543dcdce9a5928b38540bc546a7b74b5d80d7006d7f38bf7f60'
spec = importlib.util.spec_from_file_location('chain6_v10', tgt); C = importlib.util.module_from_spec(spec)
sys.modules['chain6_v10'] = C; spec.loader.exec_module(C)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import gsoprobe230 as GP
Z = C.Z
assert hashlib.sha256(open(Z.__file__, 'rb').read()).hexdigest() == '175ab6d45257922590160a70de06611383521a2e751257f644c62843d40b3011'
GP.FILES[tgt] = 'chain6_v10'; GP.FILES[os.path.realpath(Z.__file__)] = 'zrd4'
GP.wrap_gso(Z, 'gso', 'zrd4.gso'); GP.wrap_gso(C, 'gso', 'chain6_v10.gso')
GP.wrap_reduce(Z, 'lll', 'zrd4.lll'); GP.wrap_reduce(Z, 'lagrange', 'zrd4.lagrange', lagr_code=Z.lagrange.__code__)
GP.wrap_reduce(C, 'lll34', 'chain6_v10.lll34')
if mode == 'sample-signed': C.USE_ZR = False
else: assert mode == 'sample'
C.sample(seed, per)
json.dump(GP.dump(), open(out, 'w'), indent=0, sort_keys=True)
