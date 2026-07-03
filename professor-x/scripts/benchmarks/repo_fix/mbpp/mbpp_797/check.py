import sys
from solution import *
try:
    assert sum_in_Range(2,5) == 8
    assert sum_in_Range(5,7) == 12
    assert sum_in_Range(7,13) == 40
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
