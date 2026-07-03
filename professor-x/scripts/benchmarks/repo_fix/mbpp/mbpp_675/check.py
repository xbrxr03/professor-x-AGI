import sys
from solution import *
try:
    assert sum_nums(2,10,11,20)==20
    assert sum_nums(15,17,1,10)==32
    assert sum_nums(10,15,5,30)==20
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
