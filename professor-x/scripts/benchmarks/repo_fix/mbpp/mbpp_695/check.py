import sys
from solution import *
try:
    assert check_greater((10, 4, 5), (13, 5, 18)) == True
    assert check_greater((1, 2, 3), (2, 1, 4)) == False
    assert check_greater((4, 5, 6), (5, 6, 7)) == True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
