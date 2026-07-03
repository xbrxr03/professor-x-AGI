import sys
from solution import *
try:
    assert find_Points(5,10,1,5) == (1,10)
    assert find_Points(3,5,7,9) == (3,9)
    assert find_Points(1,5,2,8) == (1,8)
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
