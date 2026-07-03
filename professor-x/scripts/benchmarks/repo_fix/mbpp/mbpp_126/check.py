import sys
from solution import *
try:
    assert sum(10,15) == 6
    assert sum(100,150) == 93
    assert sum(4,6) == 3
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
