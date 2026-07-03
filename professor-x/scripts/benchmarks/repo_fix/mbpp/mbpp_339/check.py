import sys
from solution import *
try:
    assert find_Divisor(2,2) == 2
    assert find_Divisor(2,5) == 2
    assert find_Divisor(5,10) == 2
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
