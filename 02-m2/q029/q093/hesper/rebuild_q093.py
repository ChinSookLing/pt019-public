import json,hashlib,re,sys
S=json.load(open('sections.json'))
L=open(S['q093/w/q093.py']['raw'],encoding='utf-8').read().split('\n')
CHORD_MID=sys.argv[1] if len(sys.argv)>1 else ''
# join broken lines (1-based idx)
L[10]=L[10].replace(' (continues in part 2)','')+CHORD_MID+L[13]
L[81]=L[81].replace(' (continues in part 3)','')+L[84]
L[172]=L[172].replace("'bytes': la (continues in part 4)",'')+L[175]
drop={12,13,14,83,84,85,174,175,176}
lines=[(i+1,l) for i,l in enumerate(L) if i+1 not in drop]
# manual levels keyed by raw 1-based line number (code part only, from 18)
lv={}
def setr(a,b,v):
    for i in range(a,b+1): lv[i]=v
setr(28,28,1); setr(30,31,1)
setr(35,36,1);lv[37]=2;lv[38]=3;setr(39,40,1);setr(41,42,2);lv[43]=1;lv[45]=1;setr(46,47,2);lv[48]=1
setr(52,57,1);lv[56]=2;lv[58]=1
lv[62]=1;setr(63,68,2)
lv[70]=1;setr(71,72,2);lv[73]=1
setr(75,76,1);setr(77,81,2);lv[82]=1
lv[88]=1;lv[89]=1;setr(90,92,2);setr(93,94,3);lv[95]=2;setr(96,98,3);setr(99,101,4);setr(102,107,2);lv[108]=1
lv[111]=1;lv[112]=1;setr(113,127,2);lv[128]=1
setr(132,135,1)
setr(137,138,1)
setr(140,143,1);lv[143]=2;lv[144]=2;lv[145]=3;lv[146]=2;lv[147]=3;setr(148,149,2);lv[151]=1
setr(153,160,1);lv[161]=2;lv[162]=2;setr(163,165,3);lv[166]=2;lv[167]=3;lv[168]=2
setr(170,172,1);lv[173]=2
cont={}  # continuation-line absolute extra spaces, keyed raw line
import itertools
def build(cont):
    out=[]
    for n,l in lines:
        if n in cont: out.append(' '*cont[n]+l)
        else: out.append('    '*lv.get(n,0)+l)
    return '\n'.join(out)
if __name__=='__main__':
    b=build(cont)
    print(len(b.encode()))
    open('q093_try.py','w').write(b)
