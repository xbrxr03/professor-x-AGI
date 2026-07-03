import sys
from solution import *
try:
    assert difference(3) == 30
    assert difference(5) == 210
    assert difference(2) == 6
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
