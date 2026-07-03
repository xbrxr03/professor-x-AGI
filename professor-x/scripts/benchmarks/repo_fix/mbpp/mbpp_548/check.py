import sys
from solution import *
try:
    assert longest_increasing_subsequence([10, 22, 9, 33, 21, 50, 41, 60]) == 5
    assert longest_increasing_subsequence([3, 10, 2, 1, 20]) == 3
    assert longest_increasing_subsequence([50, 3, 10, 7, 40, 80]) == 4 
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
