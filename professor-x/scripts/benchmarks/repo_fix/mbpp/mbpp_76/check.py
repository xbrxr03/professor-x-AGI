import sys
from solution import *
try:
    assert count_Squares(4,3) == 20
    assert count_Squares(2,2) == 5
    assert count_Squares(1,1) == 1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
