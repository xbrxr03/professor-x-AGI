import sys
from solution import *
try:
    assert find_Min([1,2,3,4,5],0,4) == 1
    assert find_Min([4,6,8],0,2) == 4
    assert find_Min([2,3,5,7,9],0,4) == 2
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
