import sys
from solution import *
try:
    assert count_Set_Bits(16) == 33
    assert count_Set_Bits(2) == 2
    assert count_Set_Bits(14) == 28
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
