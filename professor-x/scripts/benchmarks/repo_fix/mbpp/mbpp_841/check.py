import sys
from solution import *
try:
    assert get_inv_count([1, 20, 6, 4, 5], 5) == 5
    assert get_inv_count([8, 4, 2, 1], 4) == 6
    assert get_inv_count([3, 1, 2], 3) == 2
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
