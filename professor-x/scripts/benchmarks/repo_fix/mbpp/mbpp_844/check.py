import sys
from solution import *
try:
    assert get_Number(8,5) == 2
    assert get_Number(7,2) == 3
    assert get_Number(5,2) == 3
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
