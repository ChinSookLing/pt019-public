#!/usr/bin/env python3
"""Q255 runner fix (Hesper): lift CPython int<->str digit limit, then run the frozen Q254 R2 replay unchanged."""
import sys, runpy
from pathlib import Path
sys.set_int_max_str_digits(0)
assert sys.get_int_max_str_digits() == 0
sys.argv = [str(Path(__file__).with_name('replay254.py'))] + sys.argv[1:]
runpy.run_path(sys.argv[0], run_name='__main__')
