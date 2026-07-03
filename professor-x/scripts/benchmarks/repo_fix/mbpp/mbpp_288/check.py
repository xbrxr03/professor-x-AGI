import sys
from solution import *
try:
    assert modular_inverse([ 1, 6, 4, 5 ], 4, 7) == 2
    assert modular_inverse([1, 3, 8, 12, 12], 5, 13) == 3
    assert modular_inverse([2, 3, 4, 5], 4, 6) == 1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
