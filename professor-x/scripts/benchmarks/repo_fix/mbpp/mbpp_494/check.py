import sys
from solution import *
try:
    assert binary_to_integer((1, 1, 0, 1, 0, 0, 1)) == '105'
    assert binary_to_integer((0, 1, 1, 0, 0, 1, 0, 1)) == '101'
    assert binary_to_integer((1, 1, 0, 1, 0, 1)) == '53'
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
