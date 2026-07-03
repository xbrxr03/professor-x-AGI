import sys
from solution import *
try:
    assert swap_count("[]][][") == 2
    assert swap_count("[[][]]") == 0
    assert swap_count("[[][]]][") == 1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
