import sys
from solution import *
try:
    assert ncr_modp(10,2,13)==6
    assert ncr_modp(15,12,43)==25
    assert ncr_modp(17,9,18)==10
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
