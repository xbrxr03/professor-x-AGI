import sys
from solution import *
try:
    assert smallest_Divisor(10) == 2
    assert smallest_Divisor(25) == 5
    assert smallest_Divisor(31) == 31
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
