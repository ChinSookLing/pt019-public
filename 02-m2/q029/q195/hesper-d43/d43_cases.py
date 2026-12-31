# Q195 §4 D-class directed replay: appended after the Q190 CP2 replay.py instrumentation prefix (unchanged).
import csv as _csv, io as _io, contextlib as _cl, random as _rnd
D43=[r for r in _csv.DictReader(open(sys.argv[7]),delimiter='\t')]
outrows=[]
import cl7bind,dom7,d4cl7
F_=Frac
U6=[1,2,3,4,5,6]
def run(tid,entry,fn):
    global group
    group=(tid,'0')
    buf=_io.StringIO();exc=''
    try:
        with _cl.redirect_stdout(buf): fn()
    except BaseException as e: exc=type(e).__name__+': '+str(e)[:160]
    outrows.append((tid,entry,exc,sha(buf.getvalue().encode())))
def inj_dimL(val):
    def f():
        orig=dispatch7.dimL
        dispatch7.dimL=lambda u:val
        try: dispatch7.dispatch7(U6)
        finally: dispatch7.dimL=orig
    return f
def as_main(modname,argv):
    def f():
        p=root/(modname+'.py');tree=Change(modname,True).visit(ast.parse(p.read_text()))
        g=dict(sys.modules[modname].__dict__);g['__name__']='__main__'
        old=sys.argv;sys.argv=[str(p)]+argv
        try: exec(compile(ast.fix_missing_locations(tree),str(p),'exec'),g)
        finally: sys.argv=old
    return f
ufile=out/'U5.txt'
U5=[c['u'] for c in json.loads(infile.read_text()) if c.get('dim')==5]
ufile.write_text(''.join('U '+' '.join(map(str,u))+'\n' for u in U5))
A_ok=[(i,0) for i in range(1,7)]
T=[
 ('T01','directed: cl7bind.a49_w6',lambda: cl7bind.a49_w6((1,1,2,3,4),'d43')),
 ('T02','directed: cl7bind.w6_time',lambda: cl7bind.w6_time((0,1),'d43')),
 ('T03','directed: cl7bind.w6_time',lambda: cl7bind.w6_time((1,2,3,4,5,6),'d43')),
 ('T04','directed: cl7bind.w6_time',lambda: cl7bind.w6_time((1,1),'d43')),
 ('T05','directed: cl7bind.w6_time',lambda: cl7bind.w6_time((2,4,6,8,10),'d43')),
 ('T06','directed: cl7bind.c45_fallback',lambda: cl7bind.c45_fallback(U6)),
 ('T07','directed: d4cl7.lr2sq',lambda: d4cl7.lr2sq((F_(1,2),F_(1,2)),F_(1,2),0,1)),
 ('T08','injected: dispatch7.dimL->([],0)',inj_dimL(([],0))),
 ('T09','injected: dispatch7.dimL->([],6)',inj_dimL(([],6))),
 ('T10','real: dispatch7.dispatch7',lambda: dispatch7.dispatch7((1,))),
 ('T11','real: dispatch7.dispatch7',lambda: dispatch7.dispatch7((1,2,3,4,5,6.0))),
 ('T12','real: dispatch7.dispatch7',lambda: dispatch7.dispatch7((0,1,2,3,4,5))),
 ('T13','real: dispatch7.dispatch7',lambda: dispatch7.dispatch7((1,1,2,3,4,5))),
 ('T14','real: dispatch7.dispatch7',lambda: dispatch7.dispatch7((2,4,6,8,10,12))),
 ('T15','directed: g2cl7.chain_zr',lambda: g2cl7.chain_zr(U6,[(1,1,1)]*6,(1,1),[])),
 ('T16','directed: g2cl7.chain_zr',lambda: g2cl7.chain_zr(U6,[(1,1)]*5+[(1.0,1)],(1,1),[])),
 ('T17','directed: g2cl7.chain_zr',lambda: g2cl7.chain_zr(U6,[(1,1)]*5+[(0,0)],(1,1),[])),
 ('T18','directed: g2cl7.chain_zr',lambda: g2cl7.chain_zr(U6,[(1,1)]*6,(2,2),[])),
 ('T19','directed: g2cl7.chain_zr',lambda: g2cl7.chain_zr(U6,[(1,1)]*6,(1,0),[])),
 ('T20','directed: g2cl7.chain_zr',lambda: g2cl7.chain_zr(U6,A_ok,(1,0),[])),
 ('T21','main: g2cl7.py w6 190 1',as_main('g2cl7',['w6','190','1'])),
 ('T22','main: threefcl7.py check 1,2,3,4,5,6',as_main('threefcl7',['check','1,2,3,4,5,6'])),
 ('T23','main: threefcl7.py list U5.txt %d 190'%len(U5),as_main('threefcl7',['list',str(ufile),str(len(U5)),'190'])),
]
for t in T: run(*t)
hit={}
for (site,tid,_),v in cnt.items(): hit.setdefault(site,[]).append((tid,v[0]))
rows(out/'d43_triggers.tsv',['trigger','entry','exception','stdout_sha256'],outrows)
rows(out/'d43_sites.tsv',['ordinal','site_id','file_line','status','triggers(executions)'],
 [(r['ordinal'],r['site_id'],r['file_line'],'TRIGGERED' if r['site_id'] in hit else 'NOT_TRIGGERED',' '.join('%s(%d)'%x for x in sorted(hit.get(r['site_id'],[])))) for r in D43])
rows(out/'d43_counts.tsv',['site_id','trigger','executions','operand_max_bits','result_max_bits'],
 [(k[0],k[1],v[0],json.dumps(v[1]),json.dumps(v[2])) for k,v in sorted(cnt.items()) if k[0] in {r['site_id'] for r in D43}])
(out/'run.json').write_text(json.dumps(dict(python=sys.version.split()[0],fraction_source_sha256=sha(frbytes),mode=mode,triggers=len(T)),sort_keys=True)+'\n')
