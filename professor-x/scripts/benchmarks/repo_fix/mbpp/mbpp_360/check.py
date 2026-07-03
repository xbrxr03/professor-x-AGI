import sys
from solution import *
try:
    assert get_carol(2) == 7
    assert get_carol(4) == 223
    assert get_carol(5) == 959
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
