import sys
from solution import *
try:
    assert check_Even_Parity(10) == True
    assert check_Even_Parity(11) == False
    assert check_Even_Parity(18) == True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
