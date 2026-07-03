import sys
from solution import *
try:
    assert rencontres_number(7, 2) == 924
    assert rencontres_number(3, 0) == 2
    assert rencontres_number(3, 1) == 3
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
