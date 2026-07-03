import sys
from solution import *
try:
    assert lucky_num(10)==[1, 3, 7, 9, 13, 15, 21, 25, 31, 33] 
    assert lucky_num(5)==[1, 3, 7, 9, 13]
    assert lucky_num(8)==[1, 3, 7, 9, 13, 15, 21, 25]
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
