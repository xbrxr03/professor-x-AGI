import sys
from solution import *
try:
    assert fifth_Power_Sum(2) == 33
    assert fifth_Power_Sum(4) == 1300
    assert fifth_Power_Sum(3) == 276
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
