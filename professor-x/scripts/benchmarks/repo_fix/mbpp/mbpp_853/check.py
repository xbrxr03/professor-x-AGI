import sys
from solution import *
try:
    assert sum_of_odd_Factors(30) == 24
    assert sum_of_odd_Factors(18) == 13
    assert sum_of_odd_Factors(2) == 1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
