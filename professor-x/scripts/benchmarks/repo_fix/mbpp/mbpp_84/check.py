import sys
from solution import *
try:
    assert sequence(10) == 6
    assert sequence(2) == 1
    assert sequence(3) == 2
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
