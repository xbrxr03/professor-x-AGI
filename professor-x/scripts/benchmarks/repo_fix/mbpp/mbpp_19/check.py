import sys
from solution import *
try:
    assert test_duplicate(([1,2,3,4,5]))==False
    assert test_duplicate(([1,2,3,4, 4]))==True
    assert test_duplicate([1,1,2,2,3,3,4,4,5])==True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
