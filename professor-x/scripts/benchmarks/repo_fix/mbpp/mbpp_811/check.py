import sys
from solution import *
try:
    assert check_identical([(10, 4), (2, 5)], [(10, 4), (2, 5)]) == True
    assert check_identical([(1, 2), (3, 7)], [(12, 14), (12, 45)]) == False
    assert check_identical([(2, 14), (12, 25)], [(2, 14), (12, 25)]) == True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
