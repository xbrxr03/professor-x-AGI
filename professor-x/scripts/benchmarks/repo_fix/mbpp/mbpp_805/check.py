import sys
from solution import *
try:
    assert max_sum_list([[1,2,3], [4,5,6], [10,11,12], [7,8,9]])==[10, 11, 12] 
    assert max_sum_list([[3,2,1], [6,5,4], [12,11,10]])==[12,11,10] 
    assert max_sum_list([[2,3,1]])==[2,3,1] 
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
