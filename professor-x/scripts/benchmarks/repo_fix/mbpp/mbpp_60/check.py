import sys
from solution import *
try:
    assert max_len_sub([2, 5, 6, 3, 7, 6, 5, 8], 8) == 5
    assert max_len_sub([-2, -1, 5, -1, 4, 0, 3], 7) == 4
    assert max_len_sub([9, 11, 13, 15, 18], 5) == 1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
