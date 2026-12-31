"""Local adapter-only replay: original Q229 test body and FP1 functions, path relocation and setup boundary only.
Does not run swap218 full dispatch loader. Source files untouched; explicit local imports verify pins."""
import sys, types, ast, hashlib, importlib.util, pathlib
p=pathlib.Path(sys.argv[1]).resolve()
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def load(name,f,source=None):
 m=types.ModuleType(name);m.__file__=str(f);sys.modules[name]=m
 exec(compile(f.read_text() if source is None else source,str(f),'exec'),m.__dict__);return m
P=p/'q132/cl7chain_v4/plane7.py';D=p/'q218/cl7chain_v6-lr7/d4cl7.py';L=p/'q218/cl7chain_v6-lr7/lr7bind6.py';I=p/'q214/a02/lr7ip.py';F=p/'q224/fp224.py';T=p/'q229/test229.py'
pins={P:'6f9d792d68e634c9c48a4bc64dbd31316f45a1d3fef5342e4cbe4b6011034c1c',D:'943f1f9743b009bf65a9b3fd3fc221c3ee71d6e26a0b7e28fcb426433384c258',L:'cbc9312b40e7f5f0c351f2218b9549136baa7e24414aad1359e637ba86a7f713',I:'752caa21e9bc224bef297fd949b1fa54a8453311f333f1d4d461c3ec1b9ba873',F:'21d7fe9a89112a5de352e65364e34118f124282cc867abe86b4214486bd7f69a'}
for f,h in pins.items():assert sha(f)==h,(f,sha(f))
plane=load('plane7',P)
def relocate(f):return f.read_text().replace('/tmp/pt019a/02-m2/q029',str(p))
lb=load('lr7bind6',L,relocate(L))
dm=types.ModuleType('d4cl7');dm.__file__=str(D);dm.LB=lb;dm.P7=plane;sys.modules['d4cl7']=dm
a=ast.parse(D.read_text());nodes=[n for n in a.body if isinstance(n,(ast.ClassDef,ast.FunctionDef)) and n.name in ('ok','R7NoClosedTime','witness')]
assert len(nodes)==3;exec(compile(ast.Module(body=nodes,type_ignores=[]),str(D),'exec'),dm.__dict__)
sw=types.ModuleType('swap218');sw.setup=lambda *a,**kw:(None,None);sys.modules['swap218']=sw
fp=load('fp224',F,relocate(F))
if sys.argv[2]=='selftest':fp.selftest()
else:exec(compile(relocate(T),str(T),'exec'),{'__name__':'__main__','__file__':str(T)})
