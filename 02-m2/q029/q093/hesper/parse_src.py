import re,hashlib,os,sys,json
t=open('/workspace/web/notes/a620fb57-25d5-4df2-8290-ec9cfce7aeb5/claude-tu_tw52nsj4b2tvlgc44eb4a7ey5w/pt019-q093-a02-src.md',encoding='utf-8').read().split('\n')
files=[];cur=None
for line in t:
    m=re.match(r'==== BEGIN FILE path=(\S+) sha256=(\w+) bytes=(\d+) final_newline=(\d)',line)
    if m: cur=dict(path=m[1],sha=m[2],bytes=int(m[3]),fn=int(m[4]),lines=[]);continue
    if cur and line.startswith('==== END FILE path='+cur['path']) and line.strip()=='==== END FILE path='+cur['path']:
        files.append(cur);cur=None;continue
    if cur: cur['lines'].append(line)
os.makedirs('raw',exist_ok=True)
res={}
for f in files:
    b=('\n'.join(f['lines'])+('\n' if f['fn'] else '')).encode()
    h=hashlib.sha256(b).hexdigest()
    p='raw/'+f['path'].replace('/','__')
    open(p,'wb').write(b)
    print(f['path'],len(b),f['bytes'],'OK' if h==f['sha'] else 'MISMATCH')
    res[f['path']]=dict(sha=f['sha'],bytes=f['bytes'],raw=p,ok=h==f['sha'])
json.dump(res,open('sections.json','w'),indent=1)
