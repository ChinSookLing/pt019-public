import sys,re,time
sys.path.insert(0,'.')
from PT019_TFN_F_v01 import attempt
tot=0;miss=[];paths={}
for fn in sys.argv[1:]:
    for line in open(fn):
        nums=[int(x) for x in re.findall(r'-?\d+',line)]
        if len(nums)<2: continue
        V=tuple(nums)
        p,path=attempt(V); tot+=1
        if p is None: miss.append(V)
        else:
            br=path[-1][2] if path else '?'; paths[br]=paths.get(br,0)+1
print('tot',tot,'miss',len(miss),miss[:3],paths)
