import sys
from solution import *
try:
    assert sum_of_square(4) == 70
    assert sum_of_square(5) == 252
    assert sum_of_square(2) == 6
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
