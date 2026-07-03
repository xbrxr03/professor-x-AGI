import sys
from solution import *
try:
    assert find_First_Missing([0,1,2,3],0,3) == 4
    assert find_First_Missing([0,1,2,6,9],0,4) == 3
    assert find_First_Missing([2,3,5,8,9],0,4) == 0
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
