import sys
from solution import *
try:
    assert front_and_rear((10, 4, 5, 6, 7)) == (10, 7)
    assert front_and_rear((1, 2, 3, 4, 5)) == (1, 5)
    assert front_and_rear((6, 7, 8, 9, 10)) == (6, 10)
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
