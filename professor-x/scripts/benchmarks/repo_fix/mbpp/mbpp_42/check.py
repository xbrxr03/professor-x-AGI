import sys
from solution import *
try:
    assert find_Sum([1,2,3,1,1,4,5,6],8) == 3
    assert find_Sum([1,2,3,1,1],5) == 3
    assert find_Sum([1,1,2],3) == 2
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
