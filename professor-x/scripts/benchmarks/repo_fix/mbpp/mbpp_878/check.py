import sys
from solution import *
try:
    assert check_tuples((3, 5, 6, 5, 3, 6),[3, 6, 5]) == True
    assert check_tuples((4, 5, 6, 4, 6, 5),[4, 5, 6]) == True
    assert check_tuples((9, 8, 7, 6, 8, 9),[9, 8, 1]) == False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
