import sys
from solution import *
try:
    assert cube_Sum(2) == 28
    assert cube_Sum(3) == 153
    assert cube_Sum(4) == 496
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
