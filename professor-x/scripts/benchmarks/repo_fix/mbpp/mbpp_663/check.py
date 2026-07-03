import sys
from solution import *
try:
    assert find_max_val(15, 10, 5) == 15
    assert find_max_val(187, 10, 5) == 185
    assert find_max_val(16, 11, 1) == 12
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
