import sys
from solution import *
try:
    assert find_angle(47,89)==44
    assert find_angle(45,95)==40
    assert find_angle(50,40)==90
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
