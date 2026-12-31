#!/bin/sh
# PT019-Q076-A02 rerun; needs ../a49/lattice.py (da729a71...) and ../a49/selector.py (43310791...)
python3 -I q076.py cof > cof.out
python3 -I q076.py hkzc > hkzc.out
python3 -I q076.py aff1 > aff1.out
python3 -I q076.py aff2 2 > aff2.out        # about 4-6 minutes on 2 cores
