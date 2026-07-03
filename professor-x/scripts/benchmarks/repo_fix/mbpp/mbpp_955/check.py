import sys
from solution import *
try:
    assert is_abundant(12)==True
    assert is_abundant(13)==False
    assert is_abundant(9)==False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
