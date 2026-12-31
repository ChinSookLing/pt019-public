"""Check serialized trees with cert20 only. No imports from any solver."""
from pathlib import Path
from cert20 import verify,loads
import sys
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
if not __debug__:raise RuntimeError
rows=loads(Path('records20.json').read_text())
yes=no=wrap=0
for name,V,A,d,res in rows:
    assert verify(V,A,d,res)
    if 'empty' in res:no+=1
    else:
        yes+=1
        wrap+=int(res['left']>=1)
print('records',len(rows),'positive',yes,'negative',no,'wrapped',wrap)
def reject(row):
    try:verify(*row[1:])
    except (ValueError,KeyError,AssertionError,TypeError):return
    raise AssertionError('accepted corruption')
row=rows[0];row[-1]['t']+=1;reject(row)
row=next(r for r in rows if 'empty' in r[-1] and r[-1]['empty'][0]=='split')
node=row[-1]['empty']
assert node[-1]
node[-1].pop(next(iter(node[-1])));reject(row)
print('corruption controls 2/2')

