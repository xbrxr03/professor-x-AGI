import sys
from solution import *
try:
    assert find_Nth_Digit(1,2,1) == 5
    assert find_Nth_Digit(3,5,1) == 6
    assert find_Nth_Digit(5,6,5) == 3
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
