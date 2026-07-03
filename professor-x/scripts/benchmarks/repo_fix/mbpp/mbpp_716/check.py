import sys
from solution import *
try:
    assert rombus_perimeter(10)==40
    assert rombus_perimeter(5)==20
    assert rombus_perimeter(4)==16
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
