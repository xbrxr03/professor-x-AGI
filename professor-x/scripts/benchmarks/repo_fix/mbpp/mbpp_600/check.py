import sys
from solution import *
try:
    assert is_Even(1) == False
    assert is_Even(2) == True
    assert is_Even(3) == False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
