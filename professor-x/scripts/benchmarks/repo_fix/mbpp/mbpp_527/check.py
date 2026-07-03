import sys
from solution import *
try:
    assert get_pairs_count([1, 5, 7, -1, 5], 5, 6) == 3
    assert get_pairs_count([1, 5, 7, -1], 4, 6) == 2
    assert get_pairs_count([1, 1, 1, 1], 4, 2) == 6
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
