import sys
from solution import *
try:
    assert find_triplet_array([1, 4, 45, 6, 10, 8], 6, 22) == (4, 10, 8)
    assert find_triplet_array([12, 3, 5, 2, 6, 9], 6, 24) == (12, 3, 9)
    assert find_triplet_array([1, 2, 3, 4, 5], 5, 9) == (1, 3, 5)
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
