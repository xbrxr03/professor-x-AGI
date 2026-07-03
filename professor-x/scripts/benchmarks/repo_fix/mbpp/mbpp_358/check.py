import sys
from solution import *
try:
    assert moddiv_list([4,5,6],[1, 2, 3])==[0, 1, 0]
    assert moddiv_list([3,2],[1,4])==[0, 2]
    assert moddiv_list([90,120],[50,70])==[40, 50]
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
