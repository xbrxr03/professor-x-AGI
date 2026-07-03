import sys
from solution import *
try:
    assert move_last([1,2,3,4]) == [2,3,4,1]
    assert move_last([2,3,4,1,5,0]) == [3,4,1,5,0,2]
    assert move_last([5,4,3,2,1]) == [4,3,2,1,5]
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
