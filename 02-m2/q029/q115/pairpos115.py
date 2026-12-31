"""Q115 (Hesper): for every CL7 chain input of Q111 that reached the rank-2 'table' route (d4cl7.witness), recompute the
first-hit position of the pair phase (d4cl7 L19-24: 15 pairs i<j, D=u_i+u_j, a=1..D-1, closed 7*min>=D) and compare with
5*sum(u)-15 (total candidates). Pure replay of the pair loop; no A49/C45 call. Input: Q111 logs chain45.out, chain46.out."""
import sys, re
def ok(u,a,D): return 0<a<D and all(7*min(a*v%D,D-a*v%D)>=D for v in u)
rows=[]
for f in sys.argv[1:]:
    for ln in open(f):
        if not ln.startswith('u=') or 'rank 2: table' not in ln: continue
        u=list(map(int,ln[2:].split()[0].split(',')))
        cnt=0; hit=None
        for i in range(6):
            for j in range(i+1,6):
                D=u[i]+u[j]
                for a in range(1,D):
                    cnt+=1
                    if ok(u,a,D): hit=(i,j,a,D); break
                if hit: break
            if hit: break
        m=re.search(r'rank 2: table (\d+)/(\d+)',ln); tot=5*sum(u)-15
        rows.append((f.split('/')[-1],u,hit,cnt,tot,(int(m.group(1)),int(m.group(2)))))
for r in rows: print('%s\tu=%s\thit=%s\tcand=%d\t5S-15=%d\tratio=%.4f\tlogged=%d/%d\tsame=%s'%(r[0],','.join(map(str,r[1])),r[2],r[3],r[4],r[3]/r[4],r[5][0],r[5][1],(r[2][2],r[2][3])==r[5] if r[2] else None))
print('N=%d  all_hit=%s  max_cand=%d  max_ratio=%.4f  first_pair(0,1)=%d  logged_equal=%d  max_5S-15=%d'%(len(rows),all(r[2] for r in rows),max(r[3] for r in rows),max(r[3]/r[4] for r in rows),sum(1 for r in rows if r[2][:2]==(0,1)),sum(1 for r in rows if (r[2][2],r[2][3])==r[5]),max(r[4] for r in rows)))
