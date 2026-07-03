import sys
from solution import *
try:
    assert sum_Square(25) == True
    assert sum_Square(24) == False
    assert sum_Square(17) == True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
