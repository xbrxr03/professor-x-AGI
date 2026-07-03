import sys
from solution import *
try:
    assert multiply_num((8, 2, 3, -1, 7))==-67.2
    assert multiply_num((-10,-20,-30))==-2000.0
    assert multiply_num((19,15,18))==1710.0
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
