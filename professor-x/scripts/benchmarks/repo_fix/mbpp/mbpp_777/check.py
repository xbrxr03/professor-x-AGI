import sys
from solution import *
try:
    assert find_Sum([1,2,3,1,1,4,5,6],8) == 21
    assert find_Sum([1,10,9,4,2,10,10,45,4],9) == 71
    assert find_Sum([12,10,9,45,2,10,10,45,10],9) == 78
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
