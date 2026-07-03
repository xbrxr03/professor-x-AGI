import sys
from solution import *
try:
    assert diameter_circle(10)==20
    assert diameter_circle(40)==80
    assert diameter_circle(15)==30
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
