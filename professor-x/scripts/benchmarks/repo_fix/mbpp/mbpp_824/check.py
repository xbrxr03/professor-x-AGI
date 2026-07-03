import sys
from solution import *
try:
    assert remove_even([1,3,5,2]) == [1,3,5]
    assert remove_even([5,6,7]) == [5,7]
    assert remove_even([1,2,3,4]) == [1,3]
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
