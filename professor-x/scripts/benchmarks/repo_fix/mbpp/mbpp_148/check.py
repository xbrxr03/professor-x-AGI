import sys
from solution import *
try:
    assert sum_digits_twoparts(35)==17
    assert sum_digits_twoparts(7)==7
    assert sum_digits_twoparts(100)==19
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
