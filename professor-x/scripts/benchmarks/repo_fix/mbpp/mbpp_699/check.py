import sys
from solution import *
try:
    assert min_Swaps("1101","1110") == 1
    assert min_Swaps("1111","0100") == "Not Possible"
    assert min_Swaps("1110000","0001101") == 3
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
