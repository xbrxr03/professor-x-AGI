import sys
from solution import *
try:
    assert increasing_trend([1,2,3,4]) == True
    assert increasing_trend([4,3,2,1]) == False
    assert increasing_trend([0,1,4,9]) == True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
