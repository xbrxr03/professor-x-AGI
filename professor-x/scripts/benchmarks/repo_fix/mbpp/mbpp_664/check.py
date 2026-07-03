import sys
from solution import *
try:
    assert average_Even(2) == 2
    assert average_Even(4) == 3
    assert average_Even(100) == 51
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
