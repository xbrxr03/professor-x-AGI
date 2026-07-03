import sys
from solution import *
try:
    assert is_woodall(383) == True
    assert is_woodall(254) == False
    assert is_woodall(200) == False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
