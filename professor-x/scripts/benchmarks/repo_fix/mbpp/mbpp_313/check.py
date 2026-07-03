import sys
from solution import *
try:
    assert pos_nos([-1,-2,1,2]) == 1,2
    assert pos_nos([3,4,-5]) == 3,4
    assert pos_nos([-2,-3,1]) == 1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
