import sys
from solution import *
try:
    assert rombus_area(10,20)==100
    assert rombus_area(10,5)==25
    assert rombus_area(4,2)==4
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
