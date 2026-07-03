import sys
from solution import *
try:
    assert count_Rectangles(2) == 8
    assert count_Rectangles(1) == 1
    assert count_Rectangles(0) == 0
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
