import sys
from solution import *
try:
    assert find_longest_conseq_subseq([1, 2, 2, 3], 4) == 3
    assert find_longest_conseq_subseq([1, 9, 3, 10, 4, 20, 2], 7) == 4
    assert find_longest_conseq_subseq([36, 41, 56, 35, 44, 33, 34, 92, 43, 32, 42], 11) == 5
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
