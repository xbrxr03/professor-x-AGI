import sys
from solution import *
try:
    assert last_Two_Digits(7) == 40
    assert last_Two_Digits(5) == 20
    assert last_Two_Digits(2) == 2
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
