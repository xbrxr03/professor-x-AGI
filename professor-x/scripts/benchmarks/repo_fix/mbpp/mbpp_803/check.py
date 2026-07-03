import sys
from solution import *
try:
    assert is_Perfect_Square(10) == False
    assert is_Perfect_Square(36) == True
    assert is_Perfect_Square(14) == False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
