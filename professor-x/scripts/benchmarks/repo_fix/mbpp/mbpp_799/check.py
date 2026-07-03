import sys
from solution import *
try:
    assert left_Rotate(16,2) == 64
    assert left_Rotate(10,2) == 40
    assert left_Rotate(99,3) == 792
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
