import sys
from solution import *
try:
    assert product_Equal(2841) == True
    assert product_Equal(1234) == False
    assert product_Equal(1212) == False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
