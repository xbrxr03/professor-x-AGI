import sys
from solution import *
try:
    assert mutiple_tuple((4, 3, 2, 2, -1, 18)) == -864
    assert mutiple_tuple((1,2,3)) == 6
    assert mutiple_tuple((-2,-4,-6)) == -48
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
