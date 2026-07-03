import sys
from solution import *
try:
    assert power(3,4) == 81
    assert power(2,3) == 8
    assert power(5,5) == 3125
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
