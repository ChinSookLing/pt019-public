import csv,hashlib
src='/tmp/z/cp02/PT019-Q177-GPT-C-CP02/primitive_cost.tsv'
rows=[r for r in csv.DictReader(open(src),delimiter='\t') if r['locator']=='plane7.py:60,62']
out=open('q188_cp02_dedup_map.tsv','w')
out.write('model\tunit\tlayer\tclip\tn_input_bound\tneed_2(n+2)\tcp02_count\tcovered\n')
for r in rows:
    c,l=r['unit'].split('_'); l=int(l); clip=int(c[-1])
    n=5+2*(l-1)+(clip-1)  # input point bound implied by CP02 slot layout
    need=2*(n+2); out.write(f"{r['model']}\t{r['unit']}\t{l}\t{clip}\t{n}\t{need}\t{r['count']}\t{int(r['count'])>=need}\n")
out.close()
