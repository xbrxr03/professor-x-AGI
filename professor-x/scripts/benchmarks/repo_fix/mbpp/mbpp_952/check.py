import sys
from solution import *
try:
    assert nCr_mod_p(10, 2, 13) == 6
    assert nCr_mod_p(11, 3, 14) == 11
    assert nCr_mod_p(18, 14, 19) == 1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
