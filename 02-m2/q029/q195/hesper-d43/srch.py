#!/usr/bin/env python3
"""Q190 CP2 read-only AST replay; no third-party modules. Run each mode in its own process."""
import ast,builtins,csv,hashlib,importlib.abc,importlib.util,json,operator,os,sys
from collections import Counter,defaultdict
from pathlib import Path
from types import SimpleNamespace
root,inputs,sites,infile,out,mode=sys.argv[1:7]
root,inputs,sites,infile,out=map(lambda z:Path(z).resolve(),(root,inputs,sites,infile,out))
assert mode in ('frozen','trace') and __debug__
out.mkdir(exist_ok=True,parents=True)
os.environ['PT019_Q111_A49']='v2'
frozen=inputs/'frozen'
sys.path.insert(0,str(frozen))
book={r['site_id']:r for r in csv.DictReader(sites.open(),delimiter='\t')}
mods={r['file_line'].split('.py:')[0] for r in book.values()}
sha=lambda b:hashlib.sha256(b).hexdigest()
for m in mods:
 assert {r['version_sha256'] for r in book.values() if r['file_line'].startswith(m+'.py:')}=={sha((root/(m+'.py')).read_bytes())}
B={k:getattr(operator,v) for k,v in dict(Add='add',Sub='sub',Mult='mul',Div='truediv',FloorDiv='floordiv',Mod='mod',Pow='pow',LShift='lshift',RShift='rshift',BitAnd='and_',BitOr='or_',BitXor='xor',USub='neg',UAdd='pos').items()}
C=dict(Eq=operator.eq,NotEq=operator.ne,Lt=operator.lt,LtE=operator.le,Gt=operator.gt,GtE=operator.ge,Is=operator.is_,IsNot=operator.is_not,In=lambda a,b:a in b,NotIn=lambda a,b:a not in b)
INIT=('load','-')
group=INIT
cnt={}
stack=[]
internal={}
depths={}
Frac=None
event_hash=hashlib.sha256()
def width(v):
 if type(v) in (int,bool): return (int(v).bit_length(),0)
 if Frac is not None and type(v) is Frac:return(v.numerator.bit_length(),v.denominator.bit_length())
 return (0,0)
def up(a,b):
 return tuple(max(x,y) for x,y in zip(a,b))
def record(site,vs,y,local,children,macro=0,err=False):
 k=(site,*group)
 s=cnt.setdefault(k,[0,[],(0,0),(0,0),(0,0),0,0,0,0,Counter(),set(),0,0])
 s[0]+=1
 for i,v in enumerate(vs):
  w=width(v)
  if len(s[1])==i:s[1].append(w)
  else:s[1][i]=up(s[1][i],w)
 r=width(y);s[2]=up(s[2],r);s[3]=up(s[3],local['raw'])
 s[4]=up(s[4],local['pair'])
 s[5]=max(s[5],local['max'])
 s[6]=max(s[6],local['n'])
 s[7]+=local['n'];s[8]+=macro
 s[9][local['kind']]+=1;s[10].update(children)
 s[11]+=bool(err)
 s[12]=max(s[12],local['depth'])
def fnframe():
 return dict(raw=(0,0),pair=(0,0),max=0,n=0,kind='scalar-or-control',depth=0)
def intop(sid,op,*v):
 y=B[op](*v); add_internal(sid,v,y);return y
def intcall(sid,f,*a,**kw):
 y=f(*a,**kw);add_internal(sid,a,y);return y
def add_internal(sid,a,y):
 bucket=stack[-1][1] if stack else None
 if bucket is None:return
 def b(v):return int(v).bit_length() if type(v) in (int,bool) else 0
 iw=max(map(b,a),default=0);ow=b(y)
 bucket['max']=max(bucket['max'],iw,ow);bucket['n']+=1;bucket['depth']=max(bucket['depth'],depths[sid])
 z=internal.setdefault((stack[-1][0],sid,*group),[0,0,0])
 z[0]+=1;z[1]=max(z[1],iw);z[2]=max(z[2],ow)
def pair(v):
 if isinstance(v,int):return(v,1)
 if type(v) is Frac:return(v.numerator,v.denominator)
 return None
def raw_pair(op,v):
 if not v:return(0,0)
 if op=='call:F' and len(v)==2 and all(type(x) is int for x in v):return width(v[0])[0],width(v[1])[0]
 if not any(type(x) is Frac for x in v):return (0,0)
 p=[pair(x) for x in v]
 if not all(p):return(0,0)
 if len(p)==1:return tuple(abs(z).bit_length() for z in p[0])
 if len(p)!=2:return(0,0)
 (a,b),(c,d)=p
 if op in ('Add','Sub'):
  n=a*d+(1 if op=='Add' else -1)*c*b;q=b*d
 elif op=='Mult':n,q=a*c,b*d
 elif op=='Div':n,q=a*d,b*c
 elif op=='Mod' and c:
  k=(a*d)//(b*c);n,q=a*d-k*c*b,b*d
 else:return (0,0)
 return abs(n).bit_length(),abs(q).bit_length()
def invoke(site,f,args,kw,op='',macro=0):
 if stack:stack[-1][2].add(site)
 b=fnframe();child=set()
 b['raw']=raw_pair(op,args)
 if b['raw']!=(0,0) or any(Frac is not None and type(x) is Frac for x in args):b['kind']='fraction'
 stack.append((site,b,child))
 try:
  y=f(*args,**kw)
 except BaseException:
  record(site,args,None,b,child,macro,True);raise
 else:
  if b['kind']=='fraction' and b['raw']!=(0,0): b['pair']=width(y)
  record(site,args,y,b,child,macro);return y
 finally:stack.pop()
def op(site,kind,*args): return invoke(site,B[kind],args,{},kind)
def compare(sids,ops,thunks):
 left=thunks[0]()
 for i,(sid,o) in enumerate(zip(sids,ops)):
  right=thunks[i+1]()
  res=invoke(sid,C[o],(left,right),{},o)
  if i<len(sids)-1 and not res:return res
  left=right
 return res
def call(site,f,*a,**kw):
 tag=book[site]['primitive'].split(':')[-1]
 if f is Frac:return invoke(site,f,a,kw,'call:F')
 if f not in (sum,min,max) and tag not in ('index','sort'):return invoke(site,f,a,kw)
 # Preserve argument evaluation order and the builtin's consumption of the generator.
 seq=[]
 def collect(iterable):
  for z in iterable:
   seq.append(z);yield z
 b=fnframe();child=set()
 if stack:stack[-1][2].add(site)
 stack.append((site,b,child))
 try:
  aa=(collect(a[0]),*a[1:]) if ((f is sum and a) or (f in (min,max) and len(a)==1)) else a
  y=f(*aa,**kw)
  if f in (min,max) and len(a)>1:seq=list(a)
  if f in (min,max): m=max(0,len(seq)-1)
  elif f is sum:
   m=len(seq)
  elif tag=='index' and type(getattr(f,'__self__',None)) is list:
   m=y-(a[1] if len(a)>1 else 0)+1
   seq=[*a,*f.__self__[:y+1]]
  else:m=0
  if seq and all(type(v) in (int,bool,Frac) for v in seq):
   w=(0,0)
   for x in seq:w=up(w,width(x))
   b['max']=max(b['max'],*w)
   # Record widest input independently from argument positions for iterable macros.
   b['kind']='stream-numeric'
   aa=(max(seq,key=lambda x:max(width(x))),)
  else:aa=a
  record(site,aa,y,b,child,m)
  return y
 except BaseException:
  record(site,a,None,b,child,err=True);raise
 finally:stack.pop()
def tup(values):return ast.Tuple(values,ast.Load())
def name(s):return ast.Name(s,ast.Load())
def con(s):return ast.Constant(s)
def mkcall(f,*a,kw=()):return ast.Call(name(f),list(a),list(kw))
def key(n,m,i=1):return f'CL7v4:{m}:{n.lineno}:{n.col_offset}-{n.end_lineno}:{n.end_col_offset}:{i}'
def ek(n):return f'{n.lineno}:{n.col_offset}-{n.end_lineno}:{n.end_col_offset}'
def thunk(x):return ast.Lambda(ast.arguments(posonlyargs=[],args=[],kwonlyargs=[],kw_defaults=[],defaults=[]),x)
class Change(ast.NodeTransformer):
 def __init__(self,m,trace):self.m=m;self.trace=trace
 def visit_Constant(self,n):
  if n.value=='/workspace/work/pt019/q109/run':return ast.copy_location(con(str(inputs/'runtime')),n)
  if n.value=='/workspace/work/pt019/q029/q099/frozen/q058':return ast.copy_location(con(str(frozen)),n)
  return n
 def ins(self,n,kind,parts):
  sid=key(n,self.m)
  if not self.trace or sid not in book:return n
  return ast.copy_location(mkcall('_q190_op',con(sid),con(kind),*parts),n)
 def visit_BinOp(self,n):
  self.generic_visit(n);return self.ins(n,type(n.op).__name__,[n.left,n.right])
 def visit_UnaryOp(self,n):
  self.generic_visit(n);return self.ins(n,type(n.op).__name__,[n.operand])
 def visit_Compare(self,n):
  self.generic_visit(n)
  s=[key(n,self.m,i) for i in range(1,len(n.ops)+1)]
  if not self.trace or not all(z in book for z in s):return n
  return ast.copy_location(mkcall('_q190_compare',tup([con(z) for z in s]),tup([con(type(o).__name__) for o in n.ops]),tup([thunk(x) for x in [n.left,*n.comparators]])),n)
 def visit_Call(self,n):
  self.generic_visit(n);sid=key(n,self.m)
  if not self.trace or sid not in book:return n
  return ast.copy_location(mkcall('_q190_call',con(sid),n.func,*n.args,kw=n.keywords),n)
 def visit_AugAssign(self,n):
  # These pinned sources have only Name or dict subscripts (side-effect-free keys).
  self.generic_visit(n);sid=key(n,self.m)
  if not self.trace or sid not in book:return n
  load=ast.parse(ast.unparse(n.target),mode='eval').body
  if not isinstance(n.target,(ast.Name,ast.Subscript)):raise RuntimeError('unhandled augmented assignment')
  return ast.copy_location(ast.Assign([n.target],mkcall('_q190_op',con(sid),con(type(n.op).__name__),load,n.value)),n)
class Std(ast.NodeTransformer):
 def __init__(self,src):self.src=src
 def visit_BinOp(self,n):
  self.generic_visit(n);k=type(n.op).__name__
  return ast.copy_location(mkcall('_q190_intop',con(ek(n)),con(k),n.left,n.right),n) if k in B else n
 def visit_UnaryOp(self,n):
  self.generic_visit(n);k=type(n.op).__name__
  return ast.copy_location(mkcall('_q190_intop',con(ek(n)),con(k),n.operand),n) if k in B else n
 def visit_Call(self,n):
  src=ast.unparse(n.func)
  self.generic_visit(n)
  if src in ('math.gcd','divmod','op','abs'):
   return ast.copy_location(mkcall('_q190_intcall',con(ek(n)),n.func,*n.args,kw=n.keywords),n)
  return n
def depth(n):
 ds=[depth(c) for c in ast.iter_child_nodes(n)]
 d=max(ds,default=0)+(isinstance(n,(ast.BinOp,ast.UnaryOp,ast.Compare,ast.Call)))
 if isinstance(n,(ast.BinOp,ast.UnaryOp,ast.Call)) and hasattr(n,'lineno'):depths[ek(n)]=d
 return d
import fractions
fracpath=Path(fractions.__file__).resolve();frbytes=fracpath.read_bytes()
if mode=='trace':
 src=frbytes.decode();tree=ast.parse(src);depth(tree)
 fractions.__dict__.update(_q190_intop=intop,_q190_intcall=intcall)
 exec(compile(ast.fix_missing_locations(Std(src).visit(tree)),str(fracpath),'exec'),fractions.__dict__)
Frac=fractions.Fraction
class Loader(importlib.abc.MetaPathFinder,importlib.abc.Loader):
 def find_spec(self,fullname,path,target=None):
  if fullname in mods:return importlib.util.spec_from_file_location(fullname,root/(fullname+'.py'),loader=self)
 def create_module(self,spec):return None
 def exec_module(self,mod):
  mod.__dict__.update(_q190_op=op,_q190_compare=compare,_q190_call=call)
  p=Path(mod.__file__);tree=Change(mod.__name__,mode=='trace').visit(ast.parse(p.read_text()))
  exec(compile(ast.fix_missing_locations(tree),str(p),'exec'),mod.__dict__)
sys.meta_path.insert(0,Loader())
import plane7,dispatch7,g2cl7,threefcl7
import random,itertools
rng=random.Random(473);found=[];n=0
for trial in range(300):
    u=sorted(rng.sample(range(1,40),6))
    try:o=threefcl7.check(u,verbose=False)
    except Exception as e: continue
    if o.get('dimL')==5:
        n+=1
        print(u,o["best"][4],flush=True)
        if o["best"][4]=="LR2-SQ": found.append(u)
    if len(found)>=2:break
print(n,found)
