import sys
from solution import *
try:
    assert find_Min_Diff((1,5,3,19,18,25),6) == 1
    assert find_Min_Diff((4,3,2,6),4) == 1
    assert find_Min_Diff((30,5,20,9),4) == 4
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
