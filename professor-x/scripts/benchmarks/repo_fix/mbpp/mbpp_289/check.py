import sys
from solution import *
try:
    assert odd_Days(100) == 5
    assert odd_Days(50) ==6
    assert odd_Days(75) == 2
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
