import sys
from solution import *
try:
    assert same_Length(12,1) == False
    assert same_Length(2,2) == True
    assert same_Length(10,20) == True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
