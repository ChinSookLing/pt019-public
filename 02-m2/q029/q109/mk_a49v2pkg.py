# PT019-Q109: build the A49-T01 selector package with poly45 v2, deterministically.
# selector.py, lattice.py, finite.json = byte copies of the frozen v0.1 zip (f2a09e12...); poly45.py = Q093 a49v2 (a9ce1a4c...).
import hashlib, zipfile, io, sys
H = lambda b: hashlib.sha256(b).hexdigest()
FZ = 'run/zips/PT008-TF-R002-A49-T01-selector-v0.1-7a1392b09fb9.zip'
QZ = 'PT019-Q093-A02.zip'
fb = open(FZ, 'rb').read(); assert H(fb) == 'f2a09e1251c71b2bb25f7f564521f0a5236eb08dd3c2d3a0cc2e2b8c5997a54a'
qb = open(QZ, 'rb').read(); assert H(qb) == 'adecff10413299ee0108cda9340f16cb936c385754cfc12d04990e3f5468e5f2'
fz, qz = zipfile.ZipFile(io.BytesIO(fb)), zipfile.ZipFile(io.BytesIO(qb))
PIN = {'selector.py': '43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad',
       'lattice.py': 'da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb',
       'finite.json': 'ac9e2b951b205d02242fea7734553d05807c2f698b4ebf469a6a378f47ec9b72',
       'poly45.py': 'a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e'}
mem = {k: fz.read(k) for k in ('selector.py', 'lattice.py', 'finite.json')}
mem['poly45.py'] = qz.read('q093/a49v2/poly45.py')
for k in ('selector.py', 'lattice.py'): assert qz.read('q093/a49v2/' + k) == mem[k]          # Q093 a49v2 = frozen bytes
assert H(fz.read('poly45.py')) == '22fa89404ad921f103ef947bcfbf586f674f4f29315d3fa41eb7f74a73f946b0'
for k, h in PIN.items(): assert H(mem[k]) == h, k
mem['Q109-NOTE.txt'] = (b'PT019-Q109 TEST package: A49-T01 selector v0.1 with poly45 v2 (a9ce1a4c...) from PT019-Q093-A02.zip q093/a49v2/.\n'
    b'selector.py, lattice.py, finite.json are byte copies of PT008-TF-R002-A49-T01-selector-v0.1-7a1392b09fb9.zip (f2a09e12...).\n')
out = io.BytesIO()
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for k in sorted(mem):
        zi = zipfile.ZipInfo(k, (1980, 1, 1, 0, 0, 0)); zi.compress_type = zipfile.ZIP_DEFLATED; zi.external_attr = 0o644 << 16
        z.writestr(zi, mem[k])
zb = out.getvalue(); name = 'run/zips/PT019-Q109-A49-T01-selector-v0.1-poly45v2.zip'
open(name, 'wb').write(zb); print(H(zb), name)
