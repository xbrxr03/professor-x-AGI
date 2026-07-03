import sys
from solution import *
try:
    assert solve([1,0,2],3) == True
    assert solve([1,2,0],3) == False
    assert solve([1,2,1],3) == True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
