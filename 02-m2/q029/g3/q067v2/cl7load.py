"""PT019-Q067 CL7 loader v2 (Hesper A03-v2) -- Q065-A00 §2 loading rule + Q070-A00 §2 data pinning. TEST tooling; stdlib only.

v2 (Q070 §2, Q069-A05 §4 TOCTOU): every manifest data file (finite.json, c36_scan.out) is read ONCE, checked against the
manifest SHA and the frozen-zip member, and those SAME verified bytes are what the package parser consumes. Package code
never re-opens a file by path: its 'from pathlib import Path' is served by a per-package shim (PinnedPath) whose
read_text()/read_bytes() return the pinned bytes for the manifest data names under the canonical root, and every other
filesystem operation raises CL7Gap; 'open' in the package builtins raises CL7Gap. Each consumption is logged with the
SHA-256 of the bytes actually handed to the parser (Package.consumed), and CL7 checks that log against the manifest.
A test hook (Package(..., after_check=fn)) runs between the byte check and the first exec, for the swap negative case.

Rule (Q065 §2): canonical absolute path, unique module names, full SHA-256 checked BEFORE any byte executes,
fail closed, package-internal bare imports disambiguated, identity re-checked after load.

How:
  * Each frozen package has a manifest: canonical root, the full SHA-256 of the frozen package zip and of every
    module / data file it needs (values recomputed from the archived zips, see PT019-Q067-SHAS.tsv).
  * For every file: read bytes from the canonical path -> sha256 must equal the manifest AND the same member read
    from the frozen zip must hash to the same value. Only then are THOSE bytes compiled (compile(bytes, path)) and
    exec'd in a fresh module named  pt019cl7.<ns>.<pkg>.<mod>. No sys.path entry, no bare name in sys.modules,
    no .pyc is read (the __pycache__ dirs next to the frozen sources are ignored).
  * Package-internal bare imports ('import selector', 'from q41_layers import ...') are resolved by a per-package
    __import__ placed in the module's own __builtins__: a name in the package manifest maps to that package's
    namespaced module; a stdlib name goes to the real import and must come from the stdlib dir; anything else
    raises CL7Gap (fail closed).
  * After load: __file__ == canonical path, file re-hashed, module objects distinct across packages, the C45-internal
    'selector' binding is the C45 selector (98b3f0ff...), A49 'Selection' type is A49's.
  * Call wrappers check return type and the integer certificate N*min(a u mod D, D - a u mod D) >= D; any mismatch
    raises CL7Gap (stop + GAP, never a silent re-route).
"""
import builtins, hashlib, os, sys, sysconfig, types, zipfile
from fractions import Fraction

sys.dont_write_bytecode = True


class CL7Gap(Exception):
    """Any hash / path / type / integer-check mismatch. Callers must stop and report GAP."""


UP = '/workspace/projects/eb9f86bf-31b4-43ad-85ac-ebba36ae3ec3/files/uploads'
MANIFEST = {
    'a49': dict(
        root='/workspace/work/pt008/close1413/a49',
        zip=UP + '/PT008-TF-R002-A49-T01-selector-v0.1-7a1392b09fb9.zip', zip_prefix='',
        zip_sha='f2a09e1251c71b2bb25f7f564521f0a5236eb08dd3c2d3a0cc2e2b8c5997a54a',
        modules={'selector': '43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad',
                 'lattice': 'da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb',
                 'poly45': '22fa89404ad921f103ef947bcfbf586f674f4f29315d3fa41eb7f74a73f946b0'},
        data={'finite.json': 'ac9e2b951b205d02242fea7734553d05807c2f698b4ebf469a6a378f47ec9b72'},
        entry='selector'),
    'c45': dict(
        root='/workspace/work/pt008/close1413/c45/reader',
        zip=UP + '/PT008-TF-R003a-C45-evidence-8bc9c3173b0f.zip', zip_prefix='reader/',
        zip_sha='39e22f4e8f46d6a2186b6a61e9745329a42e88521cd8cbb783fc54d0dfa1bfdd',
        modules={'t7': 'da69f1048267c0ef599d2507e74465b9a84372d579a20ad78b9e2974dbc28f46',
                 'q41_layers': '733b8e0f610e89d68df0113776cf08d6abbc1731907b28b56d5697c539bbdaef',
                 'q4': 'e67b0aa45dd821503c2cc43fdc57feea1d7fb597784dd819272936f6c02db278',
                 'rank3': 'f5667b0677f44103835ca7683a254bc7367949653a0e6bf3c0a7f8be63d40997',
                 'selector': '98b3f0ff273dfc2f8f5ad879fb78d0b40f3d0c6be6e88647be0193bf113cfcfa',
                 'selector7': '34586891d2dbc6bff341d7b780bde4b542ec9a5559d9be4930f49630cc101040',
                 'sub': '4e59fbf8a5b23fc5a1e9a7bf740c6268aa669237ba2abd032f6c3841ed31b07c',
                 'pairs': '671d332661497030f8763228031a60d10f094924ecc3acee3e9d5b7c99122174'},
        data={'c36_scan.out': '5f4c43ea9d285918fcc9522cf59d292079c7e838910d7f8ae4d49d0eda745fac'},
        entry='t7'),
    'f5int': dict(
        root='/workspace/work/pt008/r003a/f5int/unz/PT008-TFN-F5-INT-v1.0/F5INT',
        zip='/workspace/work/pt008/r003a/f5int/PT008-TFN-F5-INT-v1.0.zip', zip_prefix='PT008-TFN-F5-INT-v1.0/F5INT/',
        zip_sha='66e2cfc7c5dba92a718607b26aa910515911d1d9bdce66d9ac18b9d3c2eeff2c',
        modules={'f5int': '8ac56bce72e1151779df728d997fd1f52f35d5ad4627ba0949db459ed1a2f186'},
        data={}, entry='f5int'),
}
FILE_ACCESS_MODULES = frozenset({'os', 'io', '_io', 'builtins', 'shutil', 'subprocess', 'importlib', 'posix', 'nt', 'mmap', 'tempfile', 'glob', 'fileinput', 'zipfile', 'tarfile'})
STDLIB = os.path.realpath(sysconfig.get_paths()['stdlib'])
LOG = []


def _h(b): return hashlib.sha256(b).hexdigest()


def _read_pinned(path, want, zf, member):
    if not os.path.isabs(path) or os.path.realpath(path) != path:
        raise CL7Gap('non-canonical path %s' % path)
    try:
        b = open(path, 'rb').read()
    except OSError as e:
        raise CL7Gap('missing %s (%s)' % (path, e))
    got = _h(b)
    if got != want:
        raise CL7Gap('SHA MISMATCH %s got %s want %s' % (path, got, want))
    try:
        zb = zf.read(member)
    except KeyError:
        raise CL7Gap('zip member missing %s' % member)
    if _h(zb) != want:
        raise CL7Gap('ZIP MEMBER MISMATCH %s' % member)
    return b


class Package:
    def __init__(self, key, ns='main', manifest=None, after_check=None):
        m = dict((manifest or MANIFEST)[key]); self.key, self.m = key, m
        self.prefix = 'pt019cl7.%s.%s' % (ns, key)
        if any(n.startswith(self.prefix + '.') for n in sys.modules):
            raise CL7Gap('namespace already in use: %s' % self.prefix)
        zb = open(m['zip'], 'rb').read() if os.path.exists(m['zip']) else None
        if zb is None or _h(zb) != m['zip_sha']:
            raise CL7Gap('PACKAGE ZIP SHA MISMATCH %s' % m['zip'])
        import io
        self.zf = zipfile.ZipFile(io.BytesIO(zb))
        self.src, self.mods = {}, {}
        for name, want in m['modules'].items():          # every byte checked before anything executes
            self.src[name] = _read_pinned(os.path.join(m['root'], name + '.py'), want, self.zf, m['zip_prefix'] + name + '.py')
        self.data, self.consumed = {}, []
        for name, want in m['data'].items():               # v2: keep the verified bytes; the parser gets exactly these
            self.data[name] = _read_pinned(os.path.join(m['root'], name), want, self.zf, m['zip_prefix'] + name)
        if after_check is not None:                        # TEST hook: runs after every check, before any byte executes
            after_check(self)
        self.builtins = dict(vars(builtins)); self.builtins['__import__'] = self._import
        self.builtins['open'] = self._no_open
        self.pathlib = self._make_pathlib()
        self.entry = self._load(m['entry'])
        LOG.append('loaded %s as %s: %s' % (key, self.prefix, ', '.join(sorted(self.mods))))
        self.verify_identity()

    def _load(self, name):
        if name in self.mods:
            return self.mods[name]
        if name not in self.src:
            raise CL7Gap('%s: bare import %r not in manifest (fail closed)' % (self.key, name))
        path = os.path.join(self.m['root'], name + '.py')
        mod = types.ModuleType(self.prefix + '.' + name)
        mod.__file__ = path; mod.__cached__ = None; mod.__loader__ = None; mod.__package__ = None
        mod.__builtins__ = self.builtins
        self.mods[name] = mod; sys.modules[mod.__name__] = mod
        try:
            exec(compile(self.src[name], path, 'exec', dont_inherit=True), mod.__dict__)
        except CL7Gap:
            raise
        except Exception as e:
            raise CL7Gap('%s.%s failed to execute: %r' % (self.key, name, e))
        return mod

    def _no_open(self, *a, **k):
        raise CL7Gap('%s: package code tried open(%r) -- file access by path is not allowed (fail closed)' % (self.key, a[:1]))

    def _serve(self, path):
        """The only way package code obtains data: the pinned, verified bytes for a manifest data name."""
        name = os.path.basename(path)
        if os.path.dirname(path) != self.m['root'] or name not in self.data:
            raise CL7Gap('%s: data request %s is not a pinned manifest data file (fail closed)' % (self.key, path))
        b = self.data[name]
        if _h(b) != self.m['data'][name]:
            raise CL7Gap('%s: pinned bytes for %s changed in memory' % (self.key, name))
        self.consumed.append((name, _h(b)))
        return b

    def _make_pathlib(self):
        pkg = self

        class PinnedPath:
            __slots__ = ('_p',)

            def __init__(self, p):
                self._p = str(p)

            def with_name(self, name):
                return PinnedPath(os.path.join(os.path.dirname(self._p), name))

            def read_bytes(self):
                return pkg._serve(self._p)

            def read_text(self, encoding=None, errors=None):
                return pkg._serve(self._p).decode(encoding or 'utf-8', errors or 'strict')

            def __fspath__(self):
                raise CL7Gap('%s: PinnedPath %s used as a filesystem path (fail closed)' % (pkg.key, self._p))

            def __getattr__(self, a):
                raise CL7Gap('%s: PinnedPath.%s not allowed (fail closed)' % (pkg.key, a))

        mod = types.ModuleType(self.prefix + '._pathlib_shim')
        mod.Path = PinnedPath

        def _deny(a):
            raise CL7Gap('%s: pathlib.%s not available to package code (fail closed)' % (pkg.key, a))
        mod.__getattr__ = _deny
        return mod

    def _import(self, name, globals=None, locals=None, fromlist=(), level=0):
        top = name.split('.')[0]
        if level == 0 and name == 'pathlib':               # v2: data reads go to the pinned bytes, never to the disk
            return self.pathlib
        if level == 0 and top in self.m['modules']:
            if '.' in name:
                raise CL7Gap('dotted import of package module %s' % name)
            return self._load(top)
        if level == 0 and top in FILE_ACCESS_MODULES:       # v2: no route from package code to the filesystem
            raise CL7Gap('%s: import %r would give file access (fail closed)' % (self.key, name))
        if level != 0 or top not in sys.stdlib_module_names:
            raise CL7Gap('%s: import %r is neither package-internal nor stdlib (fail closed)' % (self.key, name))
        mod = builtins.__import__(name, globals, locals, fromlist, level)
        f = getattr(sys.modules.get(top), '__file__', None)
        if f is not None and not os.path.realpath(f).startswith(STDLIB):
            raise CL7Gap('stdlib module %s resolved outside stdlib: %s' % (top, f))
        return mod

    def verify_identity(self):
        for name, mod in self.mods.items():
            path = os.path.join(self.m['root'], name + '.py')
            if mod.__file__ != path or _h(open(path, 'rb').read()) != self.m['modules'][name]:
                raise CL7Gap('post-load identity/hash mismatch %s' % path)
            if sys.modules.get(mod.__name__) is not mod:
                raise CL7Gap('sys.modules entry replaced: %s' % mod.__name__)
        for name, want in self.m['data'].items():
            if _h(open(os.path.join(self.m['root'], name), 'rb').read()) != want:
                raise CL7Gap('post-load data hash mismatch %s' % name)
        return True


def _cert(u, t, N, strict_ok=True):
    if not isinstance(t, Fraction):
        raise CL7Gap('time is not a Fraction: %r' % (t,))
    a, D = t.numerator, t.denominator
    if not (0 < a < D) or not all(N * min(a * v % D, D - a * v % D) >= D for v in u):
        raise CL7Gap('integer check %d*min>=D failed for %r at %s' % (N, u, t))
    return a, D


class CL7:
    """A49-T01 + C45 (+ F5-INT) loaded side by side in one process."""
    def __init__(self, order=('a49', 'c45'), ns='main', with_f5=False):
        self.p = {}
        for k in order + (('f5int',) if with_f5 else ()):
            self.p[k] = Package(k, ns)
        A, C = self.p['a49'], self.p['c45']
        a_sel, c_sel = A.mods['selector'], C.mods['selector']
        checks = [
            a_sel is not c_sel,
            C.mods['q41_layers'].__dict__['selector'] is c_sel,
            C.mods['selector7'].__dict__['selector'] is c_sel,
            hasattr(c_sel, 'nearby_lattice_preimage') and not hasattr(a_sel, 'nearby_lattice_preimage'),
            a_sel.Selection is not c_sel.Selection,
            'branch' in a_sel.Selection.__dataclass_fields__,
            A.mods['selector'].__dict__['rule'] is A.mods['poly45'].rule,
            C.entry.centre_layer is C.mods['q41_layers'].centre_layer,
        ]
        if not all(checks):
            raise CL7Gap('cross-package identity check failed: %r' % checks)
        a_sel.finite_table()                                # v2: parses the pinned, verified finite.json bytes
        for k, p in self.p.items():                         # every manifest data file consumed from pinned bytes only
            for name, want in p.m['data'].items():
                if (name, want) not in p.consumed or any(h != p.m['data'][n] for n, h in p.consumed):
                    raise CL7Gap('%s: data %s not consumed from the pinned verified bytes: %r' % (k, name, p.consumed))
        A.verify_identity()
        self.a49, self.c45 = a_sel, C.entry
        self.A49_TYPE, self.C45_TYPE = a_sel.Selection, C.entry.Result   # pinned at load; wrappers compare against these
        self.f5 = self.p['f5int'].entry if with_f5 else None

    def a49_select(self, u):
        r = self.a49.select(tuple(u))
        if type(r) is not self.A49_TYPE:
            raise CL7Gap('A49 return type %r' % type(r))
        _cert([abs(x) for x in u], r.time, 6); return r

    def c45_read(self, u):
        r = self.c45.read(tuple(u))
        if type(r) is not self.C45_TYPE:
            raise CL7Gap('C45 return type %r' % type(r))
        _cert(u, r.time, 7); return r

    def f5_centre(self, v):
        br, d, a, strict, qs = self.f5.F5int(v)
        _cert([abs(x) for x in v], Fraction(a, d), 5); return br, d, a, strict, qs

    def recheck(self):
        return all(p.verify_identity() for p in self.p.values())
