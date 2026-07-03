import sys
from solution import *
try:
    assert last([1,2,3],1,3) == 0
    assert last([1,1,1,2,3,4],1,6) == 2
    assert last([2,3,2,3,6,8,9],3,8) == 3
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
