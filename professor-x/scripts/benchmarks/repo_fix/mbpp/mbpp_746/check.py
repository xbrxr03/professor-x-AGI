import sys
from solution import *
try:
    assert sector_area(4,45)==6.285714285714286
    assert sector_area(9,45)==31.82142857142857
    assert sector_area(9,360)==None
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
