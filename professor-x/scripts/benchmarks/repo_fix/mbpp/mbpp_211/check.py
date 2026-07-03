import sys
from solution import *
try:
    assert count_Num(2) == 1
    assert count_Num(3) == 2
    assert count_Num(1) == 1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
