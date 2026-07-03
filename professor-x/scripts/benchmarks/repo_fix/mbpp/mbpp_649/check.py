import sys
from solution import *
try:
    assert sum_Range_list([2, 1, 5, 6, 8, 3, 4, 9, 10, 11, 8, 12],8,10) == 29
    assert sum_Range_list([1,2,3,4,5],1,2) == 5
    assert sum_Range_list([1,0,1,2,5,6],4,5) == 11
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
