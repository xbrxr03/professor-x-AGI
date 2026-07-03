import sys
from solution import *
try:
    assert maximum_segments(7, 5, 2, 5) == 2
    assert maximum_segments(17, 2, 1, 3) == 17
    assert maximum_segments(18, 16, 3, 6) == 6
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
