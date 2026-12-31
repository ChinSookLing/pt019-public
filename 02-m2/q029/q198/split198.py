import csv
src='../q196/b69_sites.tsv'
r=list(csv.DictReader(open(src),delimiter='\t')); f=r[0].keys()
done={'plane7.py:62','plane7.py:69','plane7.py:139'}
grp={'A02_opus':('g2cl7','threefcl7'),'A10_qwen':('dispatch7','dom7'),'A05_deepseek':('cl7bind','d4cl7')}
for g,mods in grp.items():
  rows=[x for x in r if x['file_line'] not in done and x['file_line'].split('.py')[0] in mods]
  w=csv.DictWriter(open(f'b65_{g}.tsv','w',newline=''),fieldnames=f,delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows);print(g,len(rows))
