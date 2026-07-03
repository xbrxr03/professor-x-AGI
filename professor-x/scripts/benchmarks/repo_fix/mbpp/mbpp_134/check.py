import sys
from solution import *
try:
    assert check_last([5,7,10],3,1) == "ODD"
    assert check_last([2,3],2,3) == "EVEN"
    assert check_last([1,2,3],3,1) == "ODD"
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
