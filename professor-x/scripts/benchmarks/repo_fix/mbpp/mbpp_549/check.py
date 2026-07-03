import sys
from solution import *
try:
    assert odd_Num_Sum(1) == 1
    assert odd_Num_Sum(2) == 244
    assert odd_Num_Sum(3) == 3369
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
