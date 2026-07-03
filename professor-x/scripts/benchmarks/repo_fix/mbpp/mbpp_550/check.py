import sys
from solution import *
try:
    assert find_Max([2,3,5,6,9],0,4) == 9
    assert find_Max([3,4,5,2,1],0,4) == 5
    assert find_Max([1,2,3],0,2) == 3
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
