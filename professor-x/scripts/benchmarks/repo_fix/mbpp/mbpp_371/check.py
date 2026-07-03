import sys
from solution import *
try:
    assert smallest_missing([0, 1, 2, 3, 4, 5, 6], 0, 6) == 7
    assert smallest_missing([0, 1, 2, 6, 9, 11, 15], 0, 6) == 3
    assert smallest_missing([1, 2, 3, 4, 6, 9, 11, 15], 0, 7) == 0
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
