import sys
from solution import *
try:
    assert find(10,3) == 3
    assert find(4,2) == 2
    assert find(20,5) == 4
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
