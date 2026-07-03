import sys
from solution import *
try:
    assert Odd_Length_Sum([1,2,4]) == 14
    assert Odd_Length_Sum([1,2,1,2]) == 15
    assert Odd_Length_Sum([1,7]) == 8
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
