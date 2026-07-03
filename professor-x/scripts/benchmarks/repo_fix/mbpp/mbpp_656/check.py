import sys
from solution import *
try:
    assert find_Min_Sum([3,2,1],[2,1,3],3) == 0
    assert find_Min_Sum([1,2,3],[4,5,6],3) == 9
    assert find_Min_Sum([4,1,8,7],[2,3,6,5],4) == 6
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
