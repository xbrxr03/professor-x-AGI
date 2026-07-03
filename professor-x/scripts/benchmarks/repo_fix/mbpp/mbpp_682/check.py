import sys
from solution import *
try:
    assert mul_list([1, 2, 3],[4,5,6])==[4,10,18]
    assert mul_list([1,2],[3,4])==[3,8]
    assert mul_list([90,120],[50,70])==[4500,8400]
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
