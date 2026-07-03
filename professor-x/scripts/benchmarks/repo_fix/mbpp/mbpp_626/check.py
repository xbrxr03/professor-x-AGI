import sys
from solution import *
try:
    assert triangle_area(0) == 0
    assert triangle_area(-1) == -1
    assert triangle_area(2) == 4
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
