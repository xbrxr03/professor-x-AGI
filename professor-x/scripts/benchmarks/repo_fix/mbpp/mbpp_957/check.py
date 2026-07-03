import sys
from solution import *
try:
    assert get_First_Set_Bit_Pos(12) == 3
    assert get_First_Set_Bit_Pos(18) == 2
    assert get_First_Set_Bit_Pos(16) == 5
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
