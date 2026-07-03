import sys
from solution import *
try:
    assert get_lcm([2, 7, 3, 9, 4]) == 252
    assert get_lcm([1, 2, 8, 3]) == 24
    assert get_lcm([3, 8, 4, 10, 5]) == 120
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
