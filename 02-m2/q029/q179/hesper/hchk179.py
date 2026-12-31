import sys; sys.path.insert(0,'/workspace/work/pt019/q170/run1/frozen/q052'); import m2_first as M
bad=0
for p in range(5,3001):
    y=[-(2*p+1),p,2*p-2]; K=M.int_kernel([y],3)
    ok=any(sorted(map(abs,z))==sorted([p-2,4*p-7,p-1]) for z in K)
    r=max(max(map(abs,z)) for z in K)/max(map(abs,y))
    if not ok: bad+=1
print('family p=5..3000 mismatches',bad,'last ratio',r)
