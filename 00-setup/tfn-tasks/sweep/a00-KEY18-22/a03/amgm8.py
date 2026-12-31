import json, time
exec(open('amgm.py').read().split("out={'packs':[]}")[0])
src=open('amgm.py').read(); s=src.index('def min_cover_sum'); e=src.index('# small-N')
exec(src[s:e])
B=[607,613,619,631,641,643,647,653,659,661,673,677,683,691,701,709]
t=time.time(); mn=min_cover_sum(B,7); H=28**6
print(json.dumps(dict(N=8,pack=B,minS=mn,H=H,margin=mn/H,secs=round(time.time()-t,1))))
