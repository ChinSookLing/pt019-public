#!/usr/bin/env python3
"""Static inventory only. Never imports or runs the frozen programs."""
import ast, csv, hashlib, sys
from collections import Counter
from pathlib import Path
MODS={'dispatch7','g2cl7','threefcl7','d4cl7','plane7','dom7','cl7bind'}
RUNTIME={
'dispatch7':'dispatch7 dimL minsafe',
'g2cl7':'chain_zr umn_r7 w6 nrm rel_basis fail_bound accept_strict',
'threefcl7':'reduce12 certify',
'd4cl7':'witness lr2sq nrm ok sgn',
'plane7':'r7_read family_prep check_family polygons clip read_prepared egcd',
'dom7':'check_u check_Ax rank _c _isint',
'cl7bind':'a49_w6 w6_time nrm',
}
RUNTIME={k:set(v.split()) for k,v in RUNTIME.items()}
BUILTIN=set('abs sum min max round pow int float sorted gcd floor ceil divmod F atan2 sort index rank rank_exact basis_rows hnf2 key_L lifts entry d_fails_all int_kernel dot n2 solve zr_readout relation_basis relation_basis5 construct a49_select'.split())
OPS={'Add':'+','Sub':'-','Mult':'*','Div':'/','FloorDiv':'//','Mod':'%','Pow':'**','USub':'unary -','UAdd':'unary +','LShift':'<<','RShift':'>>','BitAnd':'&','BitOr':'|','BitXor':'^'}
MOD_ALIAS={'DOM':'dom7','G':'g2cl7','T':'threefcl7','threef':'threefcl7','D4':'d4cl7','d4':'d4cl7','P7':'plane7','CLB':'cl7bind'}
def qualified(n):
    if isinstance(n,ast.Name): return n.id
    if isinstance(n,ast.Attribute): return qualified(n.value)+'.'+n.attr
    return '<expr>'
def norm(text): return ' '.join(text.split())
def tsv(path,head,rows):
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n'); w.writerow(head);w.writerows(rows)
def parent_chain(n,ps):
    while n in ps:
        p=ps[n];yield p,n;n=p
def parse(root):
    data={}; callers={}
    for mod in sorted(MODS):
        p=root/(mod+'.py'); raw=p.read_bytes(); s=raw.decode(); tree=ast.parse(s)
        ps={child:n for n in ast.walk(tree) for child in ast.iter_child_nodes(n)}
        def fn(n, ps=ps):
            names=[p.name for p,_ in parent_chain(n,ps) if isinstance(p,ast.FunctionDef)]
            return '.'.join(reversed(names)) or '<module>'
        data[mod]=(p,hashlib.sha256(raw).hexdigest(),s,tree,ps,fn)
        for n in ast.walk(tree):
            if isinstance(n,ast.Call):
                name=qualified(n.func); pre,_,tail=name.rpartition('.')
                target=MOD_ALIAS.get(pre,pre) if pre else mod
                if tail in RUNTIME.get(target,()) or (mod=='g2cl7' and not pre and tail=='coords'):
                    scope=fn(n).split('.')[0]
                    if scope in RUNTIME[mod]:
                        callers.setdefault((target,tail),set()).add(f'{mod}.{fn(n)}:{n.lineno}')
    return data,callers
def context(mod,fn,l):
    if fn=='<module>':
        return 'LOAD','first import (per process)','load','OUTER_LOAD','Q167 BC: one-time binding'
    if fn not in RUNTIME[mod]:
        return 'DIAGNOSTIC','not called by dispatch7; standalone/reference only','diagnostic','EXCLUDE_DIAG','Q167 BC: not on frozen route'
    if mod=='plane7':
        route='R7 / '+('cache lookup (cold and warm); build only on miss' if fn=='family_prep' else 'cold-cache family stage' if fn in {'check_family','polygons','clip'} else 'per-x (cold and warm)')
        return 'dim1–5; rank2',route,'R7','CORE_R7',('Q183 §1 CP04 family' if 'family stage' in route or fn=='family_prep' else 'Q183 §1 CP04 per-x')+'; Q167 BC'
    if mod=='dispatch7':
        d='dim1–3' if 40<=l<=42 else 'dim4; rank2' if 44<=l<=47 else 'dim5; rank2 after drop' if 49<=l<=52 else 'dim1–5'
        return d, 'dispatch / '+('final closed check' if l>=55 or fn=='minsafe' else 'common prefix or selected branch'),'dispatch','OUTER',('Q160 §4.5 top-level; Q167 BC' if 40<=l<=41 else 'Q167 BC')
    if mod=='g2cl7':
        if fn=='rel_basis' or (fn=='chain_zr' and l==97):
            ref='Q160 §4.2; Q167 BC'
        elif fn=='fail_bound' or (fn=='chain_zr' and 105<=l<=116):
            ref='Q160 §4.5; Q167 BC'
        elif fn=='accept_strict' or (fn=='chain_zr' and 98<=l<=104):
            ref='Q160 §4.3–4.4 (callee ext_unit on hit); Q167 BC'
        elif fn in {'w6','nrm','umn_r7'}:
            ref='Q160 §4.1; Q167 BC'
        else:
            ref='Q167 BC'
        return 'dim1–3; rank3–5 then 2','G2 / '+('ZR miss → C3' if '§4.5' in ref else 'ZR readout (hit or miss)' if fn=='chain_zr' and l==98 else 'ZR hit/strict' if '§4.3' in ref else 'rank2 continuation' if fn=='chain_zr' and l>=117 else 'layer or entry'), 'G2', 'CORE_G2' if fn not in {'accept_strict'} else 'OUTER_CHECK',ref
    if mod=='d4cl7':
        return 'dim1–5; rank2 (ok also rank3–5)','LR2-SQ' if fn in {'lr2sq','sgn'} else 'R7 / fail-closed wrapper' if fn=='witness' else 'phase or repeated closed check','rank2','CORE_LR2' if fn in {'lr2sq','sgn'} else 'OUTER_CHECK','Q183 §1 CP04 for R7; Q167 BC'
    if mod=='threefcl7':
        return 'dim5; 5→2' if fn=='reduce12' else 'dim1–5; rank2','K1/R12 single drop 4' if fn=='reduce12' else 'rank2 shared centre, then >21L LR2-SQ / ≤21L R7','rank2','CORE_RANK2','Q160 §4.5 top-level analogue (R12 separate); Q167 BC' if fn=='reduce12' else 'Q160 §4.1 centre (rank2 adapter separate); Q167 BC'
    if mod=='cl7bind':
        return 'dim1–5; rank2–5','W6/A49 adapter (v2 default; v1 contrast only)','W6','OUTER_ADAPTER','Q160 §4.1, §4.6 partial A49; Q167 BC'
    return 'dim1–5; rank2–5','shape / gcd / Ax / rank guard','domain','OUTER_CHECK','Q167 BC (domain not free)'
def main():
    root=Path(sys.argv[1]); out=Path(sys.argv[2]); out.mkdir(exist_ok=True,parents=True)
    data,callers=parse(root); rows=[]; interfaces=[]
    for mod,(p,sha,s,tr,ps,fn_of) in data.items():
        seg=lambda n:norm(ast.get_source_segment(s,n) or '')
        events=[]
        for n in ast.walk(tr):
            if not hasattr(n,'lineno'): continue
            f=fn_of(n); f0=f.split('.')[0]
            dim,route,block,owner,ref=context(mod,f0,n.lineno)
            if (mod,f0)==('g2cl7','chain_zr') and n.lineno==97:
                ref=('Q160 §4.1' if isinstance(n,ast.Call) and qualified(n.func)=='umn_r7' else 'Q160 §4.2')+'; Q167 BC'
            path=[]; flags=[]
            for a,ch in parent_chain(n,ps):
                if isinstance(a,(ast.If,ast.IfExp,ast.While)):
                    path.append((('not ' if ch in ([a.orelse] if isinstance(a,ast.IfExp) else a.orelse) else '')+seg(a.test)) if ch is not a.test else 'test@'+str(a.lineno))
                if isinstance(a,(ast.For,ast.comprehension)):
                    path.append('for '+seg(a.target)+' in '+seg(a.iter))
                    if isinstance(a,ast.comprehension):
                        upto=a.ifs.index(ch) if ch in a.ifs else len(a.ifs)
                        path.extend('filter '+seg(x) for x in a.ifs[:upto])
                if isinstance(a,ast.BoolOp):
                    j=a.values.index(ch)
                    path.extend(('truthy ' if isinstance(a.op,ast.And) else 'falsy ')+seg(v) for v in a.values[:j])
                if isinstance(a,ast.Assert): flags.append('assert-enabled')
            expr=seg(n); conditional=' | '.join(reversed(path))+(' | '+','.join(flags) if flags else '')
            tags=[]
            if isinstance(n,(ast.BinOp,ast.AugAssign)):
                op=OPS.get(type(n.op).__name__,type(n.op).__name__)
                if op=='%' and isinstance(getattr(n,'left',None),ast.Constant) and isinstance(n.left.value,str): tags=[('string-format','outer logging or exception; not modulo')]
                elif (isinstance(n,ast.AugAssign) and 'CNT[' in expr) or (mod=='g2cl7' and 'STATS[' in expr and isinstance(n,ast.AugAssign)):
                    tags=[(op,'diagnostic counter; not mathematical arithmetic')]; owner='OUTER_LOG'
                elif mod=='plane7' and n.lineno==104:
                    tags=[(op,'tuple concatenation; not integer addition')]; owner='CORE_R7_META'
                else: tags=[(op,'typed at replay; Fraction internal work belongs to this slot')]
            elif isinstance(n,ast.UnaryOp) and type(n.op).__name__ in OPS:
                tags=[(OPS[type(n.op).__name__],'literal sign or runtime negation; separate at replay')]
            elif isinstance(n,ast.Compare):
                tags=[('compare:'+type(op).__name__,'short-circuit chain; each pair separate; object/control vs numeric at replay') for op in n.ops]
            elif isinstance(n,ast.Call):
                q=qualified(n.func); pre,_,tail=q.rpartition('.')
                target=MOD_ALIAS.get(pre,pre) if pre else mod
                if tail in BUILTIN:
                    notes={'F':'Fraction construction/normalization (one slot)','pow':'inspect modular inverse if three args','min':'expand comparisons; no extra charge for the macro','max':'expand comparisons; no extra charge for the macro','sum':'expand accumulator adds; no extra charge for the macro','sorted':'internal ordering needs separate model','sort':'internal ordering needs separate model','index':'expand equality tests through first match','atan2':'float angular order, not covered by integer/Φ_V2','gcd':'explicit gcd only, not internal Fraction gcd','zr_readout':'handoff, §4.3/4.4 not inline','int_kernel':'handoff, not an extra flat charge'}
                    tags=[('call:'+q,notes.get(tail,'call boundary or scalar conversion; classify at replay'))]
                elif tail in RUNTIME.get(target,()) or (mod=='g2cl7' and tail=='coords'):
                    tags=[('call:'+q,'in-package edge; charge body only')]
                elif q=='CL7' or q=='cl7load.CL7':
                    tags=[('call:'+q,'once per process; external implementation')]
                if tags and ('handoff' in tags[0][1] or tail in {'a49_select','construct','entry','d_fails_all','lifts','rank_exact','basis_rows','hnf2','key_L','relation_basis','relation_basis5','solve','dot','n2'} or q=='g7.rank'):
                    interfaces.append((p.name,n.lineno,f,q,dim,route,ref,'boundary; callee internals outside 7 supplied files'))
            if isinstance(n,ast.Call) and qualified(n.func) in {'log.append','R12CALLS.append','REC.append','sys.stderr.write','H'}:
                tags=[('call:'+qualified(n.func),'bookkeeping/log/load boundary; no flat arithmetic charge')]
                if f!='<module>' and block!='diagnostic': owner='OUTER_LOG'
            if isinstance(n,ast.Call) and qualified(n.func)=='CL.c45_read':
                tags=[('call:CL.c45_read','present in unused wrapper; not a dispatch7 fallback')]
            for i,(op,note) in enumerate(tags,1):
                flag=owner
                if op=='string-format':
                    flag=('OUTER_ERROR' if any(isinstance(a,ast.Raise) for a,_ in parent_chain(n,ps)) else 'OUTER_LOG') if block!='diagnostic' else owner
                if block!='diagnostic' and (mod,f.split('.')[0],n.lineno) in {('dom7','_c',14),('dispatch7','dispatch7',47),('dispatch7','dispatch7',52),('g2cl7','umn_r7',73),('g2cl7','chain_zr',102),('g2cl7','chain_zr',106),('g2cl7','chain_zr',116),('g2cl7','chain_zr',119),('cl7bind','a49_w6',67),('cl7bind','a49_w6',68),('cl7bind','w6_time',79),('cl7bind','w6_time',87),('cl7bind','w6_time',88)}: flag='OUTER_LOG'
                if mod=='g2cl7' and (n.lineno==88 and op in {'**','call:float'} or n.lineno==61 and op in {'call:math.atan2','call:float'}):
                    flag='OUTER_FLOAT'
                events.append((n.lineno,n.col_offset,n.end_lineno,n.end_col_offset,i,f,op,expr,dim,route,conditional,flag,ref,note))
        for line,col,el,ec,i,f,op,expr,dim,route,conditional,flag,ref,note in sorted(events):
            called=';'.join(sorted(callers.get((mod,f.split('.')[-1]),()))) or ('dispatch7 public entry' if (mod,f)==('dispatch7','dispatch7') else 'module import' if f=='<module>' else 'standalone or external caller')
            # Exact node span + sub-index (chained comparisons) ensures stable IDs even on multi-op lines.
            sid=f'CL7v4:{mod}:{line}:{col}-{el}:{ec}:{i}'
            rows.append((sid,sha,f'{p.name}:{line}',f,i,called,dim,route,conditional,op,flag,ref,note,expr))
    assert len(rows)==len({x[0] for x in rows}), 'site_id collision'
    tsv(out/'g6_sites.tsv',['site_id','version_sha256','file_line','function','node_primitive_index','caller_sites','dim_rank','route','execution_condition','primitive','cost_owner','reference','slot_note','source_expr'],rows)
    tsv(out/'g6_external.tsv',['file','line','function','callee','dim_rank','route','reference','status'],sorted(set(interfaces)))
    for k,v in sorted(Counter(x[10] for x in rows).items()): print(k,v)
    print('TOTAL',len(rows),'EXTERNAL_BOUNDARIES',len(set(interfaces)))
if __name__=='__main__': main()
