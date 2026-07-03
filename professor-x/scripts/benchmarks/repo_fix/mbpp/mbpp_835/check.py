import sys
from solution import *
try:
    assert slope(4,2,2,5) == -1.5
    assert slope(2,4,4,6) == 1
    assert slope(1,2,4,2) == 0
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
