import sys
from solution import *
try:
    assert str_to_tuple("1, -5, 4, 6, 7") == (1, -5, 4, 6, 7)
    assert str_to_tuple("1, 2, 3, 4, 5") == (1, 2, 3, 4, 5)
    assert str_to_tuple("4, 6, 9, 11, 13, 14") == (4, 6, 9, 11, 13, 14)
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
