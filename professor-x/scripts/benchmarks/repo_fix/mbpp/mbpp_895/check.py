import sys
from solution import *
try:
    assert max_sum_subseq([1, 2, 9, 4, 5, 0, 4, 11, 6]) == 26
    assert max_sum_subseq([1, 2, 9, 5, 6, 0, 5, 12, 7]) == 28
    assert max_sum_subseq([1, 3, 10, 5, 6, 0, 6, 14, 21]) == 44
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
