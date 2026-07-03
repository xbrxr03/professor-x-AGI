import sys
from solution import *
try:
    assert jacobsthal_lucas(5) == 31
    assert jacobsthal_lucas(2) == 5
    assert jacobsthal_lucas(4) == 17
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
