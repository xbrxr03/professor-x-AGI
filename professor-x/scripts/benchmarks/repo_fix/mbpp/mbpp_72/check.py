import sys
from solution import *
try:
    assert dif_Square(5) == True
    assert dif_Square(10) == False
    assert dif_Square(15) == True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
