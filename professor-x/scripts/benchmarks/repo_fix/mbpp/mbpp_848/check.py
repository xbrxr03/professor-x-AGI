import sys
from solution import *
try:
    assert area_trapezium(6,9,4)==30
    assert area_trapezium(10,20,30)==450
    assert area_trapezium(15,25,35)==700
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
