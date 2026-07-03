import sys
from solution import *
try:
    assert check_subset((10, 4, 5, 6), (5, 10)) == True
    assert check_subset((1, 2, 3, 4), (5, 6)) == False
    assert check_subset((7, 8, 9, 10), (10, 8)) == True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
