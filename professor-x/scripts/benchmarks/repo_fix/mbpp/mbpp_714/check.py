import sys
from solution import *
try:
    assert count_Fac(24) == 3
    assert count_Fac(12) == 2
    assert count_Fac(4) == 1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
