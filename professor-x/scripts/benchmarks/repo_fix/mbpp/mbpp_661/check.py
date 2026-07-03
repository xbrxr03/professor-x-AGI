import sys
from solution import *
try:
    assert max_sum_of_three_consecutive([100, 1000, 100, 1000, 1], 5) == 2101
    assert max_sum_of_three_consecutive([3000, 2000, 1000, 3, 10], 5) == 5013
    assert max_sum_of_three_consecutive([1, 2, 3, 4, 5, 6, 7, 8], 8) == 27
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
