import sys
from solution import *
try:
    assert check_Odd_Parity(13) == True
    assert check_Odd_Parity(21) == True
    assert check_Odd_Parity(18) == False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
