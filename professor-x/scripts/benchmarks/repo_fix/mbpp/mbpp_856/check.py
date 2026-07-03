import sys
from solution import *
try:
    assert find_Min_Swaps([1,0,1,0],4) == 3
    assert find_Min_Swaps([0,1,0],3) == 1
    assert find_Min_Swaps([0,0,1,1,0],5) == 2
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
