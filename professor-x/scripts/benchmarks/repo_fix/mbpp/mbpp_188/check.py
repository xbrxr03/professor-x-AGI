import sys
from solution import *
try:
    assert prod_Square(25) == False
    assert prod_Square(30) == False
    assert prod_Square(16) == True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
