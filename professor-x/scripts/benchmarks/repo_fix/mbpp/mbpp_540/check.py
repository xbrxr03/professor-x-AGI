import sys
from solution import *
try:
    assert find_Diff([1,1,2,2,7,8,4,5,1,4],10) == 2
    assert find_Diff([1,7,9,2,3,3,1,3,3],9) == 3
    assert find_Diff([1,2,1,2],4) == 0
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
