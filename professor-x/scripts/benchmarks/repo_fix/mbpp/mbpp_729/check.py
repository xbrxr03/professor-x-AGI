import sys
from solution import *
try:
    assert add_list([1, 2, 3],[4,5,6])==[5, 7, 9]
    assert add_list([1,2],[3,4])==[4,6]
    assert add_list([10,20],[50,70])==[60,90]
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
