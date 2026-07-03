import sys
from solution import *
try:
    assert check_valid((True, True, True, True) ) == True
    assert check_valid((True, False, True, True) ) == False
    assert check_valid((True, True, True, True) ) == True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
