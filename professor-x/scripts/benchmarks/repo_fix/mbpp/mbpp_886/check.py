import sys
from solution import *
try:
    assert sum_num((8, 2, 3, 0, 7))==4.0
    assert sum_num((-10,-20,-30))==-20.0
    assert sum_num((19,15,18))==17.333333333333332
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
