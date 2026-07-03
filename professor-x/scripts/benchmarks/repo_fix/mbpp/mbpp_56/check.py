import sys
from solution import *
try:
    assert check(70) == False
    assert check(23) == False
    assert check(73) == True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
