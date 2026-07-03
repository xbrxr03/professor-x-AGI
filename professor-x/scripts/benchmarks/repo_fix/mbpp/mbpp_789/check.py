import sys
from solution import *
try:
    assert perimeter_polygon(4,20)==80
    assert perimeter_polygon(10,15)==150
    assert perimeter_polygon(9,7)==63
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
