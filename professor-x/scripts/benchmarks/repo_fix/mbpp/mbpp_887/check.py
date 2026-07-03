import sys
from solution import *
try:
    assert is_odd(5) == True
    assert is_odd(6) == False
    assert is_odd(7) == True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
