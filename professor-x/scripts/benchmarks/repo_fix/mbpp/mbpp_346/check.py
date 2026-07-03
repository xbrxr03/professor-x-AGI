import sys
from solution import *
try:
    assert zigzag(4, 3) == 5
    assert zigzag(4, 2) == 4
    assert zigzag(3, 1) == 1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
