import sys
from solution import *
try:
    assert multiply_list([1,-2,3]) == -6
    assert multiply_list([1,2,3,4]) == 24
    assert multiply_list([3,1,2,3]) == 18
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
