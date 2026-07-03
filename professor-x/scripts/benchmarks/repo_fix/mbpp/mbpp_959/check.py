import sys
from solution import *
try:
    assert Average([15, 9, 55, 41, 35, 20, 62, 49]) == 35.75
    assert Average([4, 5, 1, 2, 9, 7, 10, 8]) == 5.75
    assert Average([1,2,3]) == 2
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
