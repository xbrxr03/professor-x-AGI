import sys
from solution import *
try:
    assert find(3,3) == 0
    assert find(10,3) == 1
    assert find(16,5) == 1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
