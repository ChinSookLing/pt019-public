"""PT019-Q078 CL7 loader v3.1 (Hesper A03; v3.1 = v3 913aed3c...1c38 + comments/docstrings only, Q081-A05 FIX-2/3) -- Q075-A00 §4 capability restriction on top of v2 (Q070-A00 §2 data pinning).
TEST tooling; stdlib only. Scope (Q075 §4): identity + read constraints for the TRUSTED frozen packages only; it is not a
sandbox for untrusted code (that needs a separate process + OS isolation).

v3 (Q073-A05 sys.modules bypass; Q075 §4): package code never receives a host module object, the host sys.modules table,
the real builtins dict, real open, os, io or importlib.
  * Explicit capability manifest per package, MANIFEST[k]['caps'] = {stdlib: {module: [attributes]}, builtins: [...],
    dunder_attrs: [...]}, equal to what audit.py derives from the frozen sources' business code (audit asserts equality).
  * 'import X' / 'from X import a' of a stdlib module returns a per-package PROXY module holding ONLY the listed attributes;
    any other attribute raises CL7Gap. A module with no business use (A49 argparse, C45 pairs' sys and random, F5-INT sys)
    gets an EMPTY proxy (restricted stub): the import statement succeeds, every attribute access fails closed.
    Not listed at all (os, io, builtins, importlib, sys where unused, ...) -> the import itself raises CL7Gap.
  * builtins: a RestrictedBuiltins mapping with only the listed names + __build_class__ + the loader's __import__;
    any other name (open, eval, exec, getattr, globals, vars, print, ...) raises CL7Gap on lookup.
  * AST gate before ANY byte executes (after the v2 SHA checks): rejects '_'-prefixed attributes not in caps.dunder_attrs,
    frame/generator/traceback/code introspection attributes (f_*, tb_*, gi_*, cr_*, ag_*, co_*), dunder names other than
    __name__/__file__/__doc__, and the denied builtins by name. The `if __name__ == '__main__':` block is exempt from the
    gate because the loader sets __name__ to 'pt019cl7....' so that block never runs (checked, N15).
  * Post-load: no global of any package module is a host module object (only package modules / own proxies / the
    pathlib shim), __builtins__ is the restricted mapping.
Everything else (canonical path, full SHA-256 before exec, zip member check, pinned data bytes, namespacing, identity
re-check, return-type + integer certificate in the wrappers) is unchanged from v2 (294b44dd...).
"""
import ast, builtins, hashlib, os, sys, sysconfig, types, zipfile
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
        entry='selector',
        caps=dict(  # v3 = audit.py derivation from business code (Q078 AUDIT.tsv); empty tuple = restricted stub
            stdlib={'argparse': (), 'dataclasses': ('dataclass',), 'fractions': ('Fraction',), 'functools': ('lru_cache',), 'itertools': ('product',), 'json': ('loads',), 'math': ('ceil', 'floor', 'gcd', 'isqrt', 'lcm')},
            builtins=('ArithmeticError', 'NotImplemented', 'ValueError', 'abs', 'all', 'any', 'divmod', 'enumerate', 'int', 'len', 'list', 'map', 'max', 'min', 'next', 'range', 'reversed', 'round', 'set', 'sorted', 'str', 'sum', 'tuple', 'type', 'zip'),
            dunder_attrs=('__floor__',))),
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
        entry='t7',
        caps=dict(  # v3 = audit.py derivation from business code (Q078 AUDIT.tsv); empty tuple = restricted stub
            stdlib={'dataclasses': ('dataclass',), 'fractions': ('Fraction',), 'functools': ('lru_cache',), 'itertools': ('combinations', 'product'), 'math': ('ceil', 'floor', 'gcd', 'isqrt', 'lcm'), 'random': (), 'sys': ()},
            builtins=('ArithmeticError', 'NotImplemented', 'RuntimeError', 'ValueError', 'abs', 'all', 'any', 'dict', 'enumerate', 'int', 'isinstance', 'iter', 'len', 'list', 'map', 'max', 'min', 'next', 'range', 'reversed', 'round', 'set', 'sorted', 'str', 'sum', 'tuple', 'type', 'zip'),
            dunder_attrs=())),
    'f5int': dict(
        root='/workspace/work/pt008/r003a/f5int/unz/PT008-TFN-F5-INT-v1.0/F5INT',
        zip='/workspace/work/pt008/r003a/f5int/PT008-TFN-F5-INT-v1.0.zip', zip_prefix='PT008-TFN-F5-INT-v1.0/F5INT/',
        zip_sha='66e2cfc7c5dba92a718607b26aa910515911d1d9bdce66d9ac18b9d3c2eeff2c',
        modules={'f5int': '8ac56bce72e1151779df728d997fd1f52f35d5ad4627ba0949db459ed1a2f186'},
        data={}, entry='f5int',
        caps=dict(  # v3 = audit.py derivation from business code (Q078 AUDIT.tsv); empty tuple = restricted stub
            stdlib={'fractions': ('Fraction',), 'itertools': (), 'math': ('floor', 'gcd'), 'random': (), 'sys': ()},
            builtins=('AssertionError', 'abs', 'all', 'len', 'map', 'max', 'min', 'next', 'pow', 'range', 'set', 'sorted', 'str'),
            dunder_attrs=())),
}
INTROSPECT_PREFIXES = ('f_', 'tb_', 'gi_', 'cr_', 'ag_', 'co_')
INTROSPECT_ATTRS = frozenset({'f_back', 'f_globals', 'f_locals', 'f_builtins', 'f_code', 'f_trace', 'tb_frame', 'tb_next',
                              'gi_frame', 'gi_code', 'gi_yieldfrom', 'cr_frame', 'cr_code', 'cr_await', 'ag_frame', 'ag_code',
                              'ag_await', 'mro'})
DENY_BUILTINS = frozenset({'open', 'eval', 'exec', 'compile', 'getattr', 'setattr', 'delattr', 'globals', 'locals', 'vars',
                           'dir', 'breakpoint', 'input', 'help', 'memoryview', 'exit', 'quit', 'copyright', 'credits',
                           'license', '__import__', '__build_class__', '__loader__', '__spec__', '__builtins__'})
GATE_NAMES_OK = frozenset({'__name__', '__file__', '__doc__'})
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
    def __init__(self, key, ns='main', manifest=None, after_check=None, ast_gate=True):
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
        self.caps = m['caps']
        if ast_gate:                                       # v3: static gate on the verified bytes, before any exec
            for name in sorted(self.src):
                self._gate(name, self.src[name])
        else:
            LOG.append('TEST ONLY: AST gate OFF for %s (%s) -- contrast runs, never used by CL7' % (key, self.prefix))
        self.builtins = self._make_builtins()
        self.std = {}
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

    def _gate(self, name, src):
        """v3 AST gate (see module doc). Raises CL7Gap on the first forbidden node; the __main__ block is exempt (dead).

        v3.1 note (Q081-A05 FIX-2), comment only: INTROSPECT_PREFIXES, INTROSPECT_ATTRS, GATE_NAMES_OK and DENY_BUILTINS are
        FIXED ENUMERATIONS of the indirect-access routes known for CPython 3.12.16 and listed as the N14 classes of neg.py
        (sys.modules / builtins / __import__ / importlib, __builtins__ and builtins.__dict__, eval/exec/globals/vars/compile/
        print/getattr, stdlib attribute chains, function __globals__, builtin __self__, __subclasses__ / mro, frame /
        traceback / generator / coroutine / code attributes). They are NOT a proof that every CPython introspection route is
        closed: completeness of the gate is GAP (Q078-A03 §4, Q080-A00 §4); only the 65 listed negatives are TEST."""
        tree = ast.parse(src, '%s/%s.py' % (self.key, name))
        dead = set()
        for n in tree.body:
            t = getattr(n, 'test', None)
            if (isinstance(n, ast.If) and isinstance(t, ast.Compare) and isinstance(t.left, ast.Name) and t.left.id == '__name__'
                    and len(t.comparators) == 1 and isinstance(t.comparators[0], ast.Constant) and t.comparators[0].value == '__main__'):
                dead |= {id(x) for x in ast.walk(n)}
        ok_attr = set(self.caps.get('dunder_attrs', ()))
        for n in ast.walk(tree):
            if id(n) in dead:
                continue
            where = '%s/%s.py L%s' % (self.key, name, getattr(n, 'lineno', '?'))
            if isinstance(n, ast.Attribute):
                if (n.attr.startswith('_') and n.attr not in ok_attr) or n.attr in INTROSPECT_ATTRS or n.attr.startswith(INTROSPECT_PREFIXES):
                    raise CL7Gap('%s: AST gate: attribute .%s refused (fail closed)' % (where, n.attr))
            elif isinstance(n, ast.Name):
                if (n.id.startswith('__') and n.id not in GATE_NAMES_OK) or n.id in DENY_BUILTINS:
                    raise CL7Gap('%s: AST gate: name %s refused (fail closed)' % (where, n.id))
            elif isinstance(n, (ast.Global, ast.Nonlocal)):
                for g in n.names:
                    if g.startswith('__'):
                        raise CL7Gap('%s: AST gate: global %s refused' % (where, g))

    def _make_builtins(self):
        pkg = self

        class RestrictedBuiltins(dict):
            """Only the granted builtins; any other lookup fails closed (overriding __getitem__ forces the slow path)."""
            def __getitem__(self, k):
                try:
                    return dict.__getitem__(self, k)
                except KeyError:
                    raise CL7Gap('%s: builtin %r not granted to package code (fail closed)' % (pkg.key, k)) from None

            def __missing__(self, k):
                raise CL7Gap('%s: builtin %r not granted to package code (fail closed)' % (pkg.key, k))
        real = vars(builtins)
        b = RestrictedBuiltins({n: real[n] for n in self.caps['builtins']})
        # v3.1 note (Q081-A05 FIX-3), comment only: the assert checks the MANIFEST-granted names only, BEFORE the next line
        # injects __import__ and __build_class__. Both names are in DENY_BUILTINS on purpose (package source may not name
        # them, AST gate); here they are supplied by the loader alone: __import__ = self._import (proxy / stub / refuse),
        # __build_class__ = the real one, needed for every class statement. No contradiction with the assert.
        assert not (set(b) & DENY_BUILTINS), 'manifest grants a denied builtin'
        b['__import__'] = self._import; b['__build_class__'] = builtins.__build_class__
        return b

    def _proxy(self, top):
        """Per-package proxy of a stdlib module with only the manifest attributes (empty list -> restricted stub)."""
        if top in self.std:
            return self.std[top]
        real = builtins.__import__(top)
        f = getattr(real, '__file__', None)
        if f is not None and not os.path.realpath(f).startswith(STDLIB):
            raise CL7Gap('stdlib module %s resolved outside stdlib: %s' % (top, f))
        pkg, allowed = self, tuple(self.caps['stdlib'][top])
        mod = types.ModuleType('%s._std.%s' % (self.prefix, top))
        mod.__doc__ = None; mod.__spec__ = None; mod.__loader__ = None
        for a in allowed:
            v = getattr(real, a)
            if isinstance(v, types.ModuleType):
                raise CL7Gap('%s: capability %s.%s is a module object (refused)' % (self.key, top, a))
            setattr(mod, a, v)

        def __getattr__(a):
            if a.startswith('__') and a.endswith('__'):     # interpreter probes (repr, copy) -- package code cannot name these (AST gate)
                raise AttributeError(a)
            raise CL7Gap('%s: %s.%s not granted (capabilities %s; host %s withheld; fail closed)'
                         % (pkg.key, top, a, list(allowed) or 'none: restricted stub', top))
        mod.__getattr__ = __getattr__
        mod.__cl7_proxy__ = (self.prefix, top)
        self.std[top] = mod
        return mod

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
        if level != 0:
            raise CL7Gap('%s: relative import %r refused (fail closed)' % (self.key, name))
        if name == 'pathlib':                              # v2: data reads go to the pinned bytes, never to the disk
            return self.pathlib
        if top in self.m['modules']:
            if '.' in name:
                raise CL7Gap('dotted import of package module %s' % name)
            return self._load(top)
        if '.' in name:
            raise CL7Gap('%s: dotted import %r refused (fail closed)' % (self.key, name))
        if top in self.caps['stdlib']:                     # v3: only an explicit proxy, never the host module
            return self._proxy(top)
        if top in FILE_ACCESS_MODULES or top == 'sys':
            raise CL7Gap('%s: import %r refused: host %s is not granted to package code (fail closed)' % (self.key, name, top))
        raise CL7Gap('%s: import %r is neither package-internal nor a granted stdlib capability (fail closed)' % (self.key, name))

    def verify_caps(self):
        """v3 post-load: no package global is a host module; builtins are the restricted mapping."""
        own = set(map(id, self.mods.values())) | set(map(id, self.std.values())) | {id(self.pathlib)}
        for name, mod in self.mods.items():
            d = mod.__dict__
            if d.get('__builtins__') is not self.builtins:
                raise CL7Gap('%s.%s: __builtins__ is not the restricted mapping' % (self.key, name))
            for g, v in d.items():
                if isinstance(v, types.ModuleType) and id(v) not in own:
                    raise CL7Gap('%s.%s: global %s is a host module %s' % (self.key, name, g, v.__name__))
                if v is sys or v is os or v is builtins or v is sys.modules:
                    raise CL7Gap('%s.%s: global %s is a host object' % (self.key, name, g))
        return True

    def verify_identity(self):
        self.verify_caps()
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
