import sys
from solution import *
try:
    assert is_subset([11, 1, 13, 21, 3, 7], 6, [11, 3, 7, 1], 4) == True
    assert is_subset([1, 2, 3, 4, 5, 6], 6, [1, 2, 4], 3) == True
    assert is_subset([10, 5, 2, 23, 19], 5, [19, 5, 3], 3) == False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
