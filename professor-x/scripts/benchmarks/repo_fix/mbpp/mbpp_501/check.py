import sys
from solution import *
try:
    assert num_comm_div(2,4) == 2
    assert num_comm_div(2,8) == 2
    assert num_comm_div(12,24) == 6
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
