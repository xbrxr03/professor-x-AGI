import sys
from solution import *
try:
    assert sum_gp(1,5,2)==31
    assert sum_gp(1,5,4)==341
    assert sum_gp(2,6,3)==728
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
