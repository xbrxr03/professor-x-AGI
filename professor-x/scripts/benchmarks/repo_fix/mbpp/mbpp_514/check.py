import sys
from solution import *
try:
    assert sum_elements((7, 8, 9, 1, 10, 7)) == 42
    assert sum_elements((1, 2, 3, 4, 5, 6)) == 21
    assert sum_elements((11, 12 ,13 ,45, 14)) == 95
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
