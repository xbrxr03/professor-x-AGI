import sys
from solution import *
try:
    assert find_fixed_point([-10, -1, 0, 3, 10, 11, 30, 50, 100],9) == 3
    assert find_fixed_point([1, 2, 3, 4, 5, 6, 7, 8],8) == -1
    assert find_fixed_point([0, 2, 5, 8, 17],5) == 0
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
