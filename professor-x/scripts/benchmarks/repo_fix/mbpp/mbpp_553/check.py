import sys
from solution import *
try:
    assert tuple_to_float((4, 56)) == 4.56
    assert tuple_to_float((7, 256)) == 7.256
    assert tuple_to_float((8, 123)) == 8.123
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
