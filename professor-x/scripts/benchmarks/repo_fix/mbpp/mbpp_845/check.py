import sys
from solution import *
try:
    assert find_Digits(7) == 4
    assert find_Digits(5) == 3
    assert find_Digits(4) == 2
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
