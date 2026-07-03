import sys
from solution import *
try:
    assert floor_Min(10,20,30) == 15
    assert floor_Min(1,2,1) == 0
    assert floor_Min(11,10,9) == 9
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
