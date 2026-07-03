import sys
from solution import *
try:
    assert removals([1, 3, 4, 9, 10,11, 12, 17, 20], 9, 4) == 5
    assert removals([1, 5, 6, 2, 8], 5, 2) == 3
    assert removals([1, 2, 3 ,4, 5, 6], 6, 3) == 2
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
