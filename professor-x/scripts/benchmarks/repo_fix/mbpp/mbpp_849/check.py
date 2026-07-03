import sys
from solution import *
try:
    assert Sum(60) == 10
    assert Sum(39) == 16
    assert Sum(40) == 7
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
