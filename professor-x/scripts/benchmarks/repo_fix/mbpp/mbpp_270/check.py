import sys
from solution import *
try:
    assert sum_even_and_even_index([5, 6, 12, 1, 18, 8],6) == 30
    assert sum_even_and_even_index([3, 20, 17, 9, 2, 10, 18, 13, 6, 18],10) == 26
    assert sum_even_and_even_index([5, 6, 12, 1],4) == 12
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
