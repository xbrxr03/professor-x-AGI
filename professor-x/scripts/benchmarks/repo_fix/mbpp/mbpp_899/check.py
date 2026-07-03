import sys
from solution import *
try:
    assert check([3,2,1,2,3,4],6) == True
    assert check([2,1,4,5,1],5) == True
    assert check([1,2,2,1,2,3],6) == True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
