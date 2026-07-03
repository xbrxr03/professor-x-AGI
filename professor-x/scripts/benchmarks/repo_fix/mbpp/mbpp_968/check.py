import sys
from solution import *
try:
    assert floor_Max(11,10,9) == 9
    assert floor_Max(5,7,4) == 2
    assert floor_Max(2,2,1) == 1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
