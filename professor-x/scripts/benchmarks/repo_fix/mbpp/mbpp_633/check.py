import sys
from solution import *
try:
    assert pair_OR_Sum([5,9,7,6],4) == 47
    assert pair_OR_Sum([7,3,5],3) == 12
    assert pair_OR_Sum([7,3],2) == 4
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
