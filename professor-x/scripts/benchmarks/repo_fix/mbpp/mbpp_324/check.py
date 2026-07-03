import sys
from solution import *
try:
    assert sum_of_alternates((5, 6, 3, 6, 10, 34)) == (46, 18)
    assert sum_of_alternates((1, 2, 3, 4, 5)) == (6, 9)
    assert sum_of_alternates((6, 7, 8, 9, 4, 5)) == (21, 18)
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
