import sys
from solution import *
try:
    assert clear_tuple((1, 5, 3, 6, 8)) == ()
    assert clear_tuple((2, 1, 4 ,5 ,6)) == ()
    assert clear_tuple((3, 2, 5, 6, 8)) == ()
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
