import sys
from solution import *
try:
    assert min_Num([1,2,3,4,5,6,7,8,9],9) == 1
    assert min_Num([1,2,3,4,5,6,7,8],8) == 2
    assert min_Num([1,2,3],3) == 2
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
