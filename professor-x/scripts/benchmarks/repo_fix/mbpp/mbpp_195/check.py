import sys
from solution import *
try:
    assert first([1,2,3,4,5,6,6],6,6) == 5
    assert first([1,2,2,2,3,2,2,4,2],2,9) == 1
    assert first([1,2,3],1,3) == 0
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
