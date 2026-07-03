import sys
from solution import *
try:
    assert max_product([1, 2, 3, 4, 7, 0, 8, 4])==(7, 8)
    assert max_product([0, -1, -2, -4, 5, 0, -6])==(-4, -6)
    assert max_product([1, 3, 5, 6, 8, 9])==(8,9)
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
