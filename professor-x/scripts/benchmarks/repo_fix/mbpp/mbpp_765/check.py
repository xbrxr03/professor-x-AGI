import sys
from solution import *
try:
    assert is_polite(7) == 11
    assert is_polite(4) == 7
    assert is_polite(9) == 13
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
