import sys
from solution import *
try:
    assert largest_subset([ 1, 3, 6, 13, 17, 18 ], 6) == 4
    assert largest_subset([10, 5, 3, 15, 20], 5) == 3
    assert largest_subset([18, 1, 3, 6, 13, 17], 6) == 4
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
