import sys
from solution import *
try:
    assert concatenate_nested((3, 4), (5, 6)) == (3, 4, 5, 6)
    assert concatenate_nested((1, 2), (3, 4)) == (1, 2, 3, 4)
    assert concatenate_nested((4, 5), (6, 8)) == (4, 5, 6, 8)
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
