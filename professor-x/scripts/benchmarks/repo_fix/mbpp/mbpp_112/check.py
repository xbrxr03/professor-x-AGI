import sys
from solution import *
try:
    assert perimeter(2,4) == 12
    assert perimeter(1,2) == 6
    assert perimeter(3,1) == 8
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
