import sys
from solution import *
try:
    assert sum_digits(345)==12
    assert sum_digits(12)==3
    assert sum_digits(97)==16
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
