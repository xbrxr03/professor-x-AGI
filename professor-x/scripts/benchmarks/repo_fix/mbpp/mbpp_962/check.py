import sys
from solution import *
try:
    assert sum_Even(2,5) == 6
    assert sum_Even(3,8) == 18
    assert sum_Even(4,6) == 10
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
