import sys
from solution import *
try:
    assert int(lobb_num(5, 3)) == 35
    assert int(lobb_num(3, 2)) == 5
    assert int(lobb_num(4, 2)) == 20
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
