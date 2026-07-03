import sys
from solution import *
try:
    assert get_Position([2,5,4],3,2) == 2
    assert get_Position([4,3],2,2) == 2
    assert get_Position([1,2,3,4],4,1) == 4
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
