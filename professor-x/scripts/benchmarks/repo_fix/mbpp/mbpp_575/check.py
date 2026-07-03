import sys
from solution import *
try:
    assert count_no(2,3,1,10) == 5
    assert count_no(3,6,4,20) == 11
    assert count_no(5,10,4,20) == 16
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
