import sys
from solution import *
try:
    assert get_odd_occurence([2, 3, 5, 4, 5, 2, 4, 3, 5, 2, 4, 4, 2], 13) == 5
    assert get_odd_occurence([1, 2, 3, 2, 3, 1, 3], 7) == 3
    assert get_odd_occurence([5, 7, 2, 7, 5, 2, 5], 7) == 5
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
