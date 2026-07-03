import sys
from solution import *
try:
    assert lcopy([1, 2, 3]) == [1, 2, 3]
    assert lcopy([4, 8, 2, 10, 15, 18]) == [4, 8, 2, 10, 15, 18]
    assert lcopy([4, 5, 6]) == [4, 5, 6]

    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
