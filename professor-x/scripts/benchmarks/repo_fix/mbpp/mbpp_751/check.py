import sys
from solution import *
try:
    assert check_min_heap([1, 2, 3, 4, 5, 6], 0) == True
    assert check_min_heap([2, 3, 4, 5, 10, 15], 0) == True
    assert check_min_heap([2, 10, 4, 5, 3, 15], 0) == False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
