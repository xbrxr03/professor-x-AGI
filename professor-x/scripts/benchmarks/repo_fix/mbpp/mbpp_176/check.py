import sys
from solution import *
try:
    assert perimeter_triangle(10,20,30)==60
    assert perimeter_triangle(3,4,5)==12
    assert perimeter_triangle(25,35,45)==105
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
