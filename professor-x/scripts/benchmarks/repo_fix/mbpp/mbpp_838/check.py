import sys
from solution import *
try:
    assert min_Swaps("0011","1111") == 1
    assert min_Swaps("00011","01001") == 2
    assert min_Swaps("111","111") == 0
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
