import sys
from solution import *
try:
    assert max_sum_increasing_subsequence([1, 101, 2, 3, 100, 4, 5], 7) == 106
    assert max_sum_increasing_subsequence([3, 4, 5, 10], 4) == 22
    assert max_sum_increasing_subsequence([10, 5, 4, 3], 4) == 10
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
