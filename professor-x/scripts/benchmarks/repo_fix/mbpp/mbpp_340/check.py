import sys
from solution import *
try:
    assert sum_three_smallest_nums([10,20,30,40,50,60,7]) == 37
    assert sum_three_smallest_nums([1,2,3,4,5]) == 6
    assert sum_three_smallest_nums([0,1,2,3,4,5]) == 6
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
