import sys
from solution import *
try:
    assert count_Hexadecimal(10,15) == 6
    assert count_Hexadecimal(2,4) == 0
    assert count_Hexadecimal(15,16) == 1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
