import sys
from solution import *
try:
    assert perimeter_pentagon(5)==25
    assert perimeter_pentagon(10)==50
    assert perimeter_pentagon(15)==75
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
