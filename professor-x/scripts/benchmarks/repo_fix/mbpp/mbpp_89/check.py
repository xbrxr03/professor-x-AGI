import sys
from solution import *
try:
    assert closest_num(11) == 10
    assert closest_num(7) == 6
    assert closest_num(12) == 11
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
