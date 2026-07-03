import sys
from solution import *
try:
    assert neg_nos([-1,4,5,-6]) == -1,-6
    assert neg_nos([-1,-2,3,4]) == -1,-2
    assert neg_nos([-7,-6,8,9]) == -7,-6
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
