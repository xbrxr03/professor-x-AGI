import sys
from solution import *
try:
    assert set_Right_most_Unset_Bit(21) == 23
    assert set_Right_most_Unset_Bit(11) == 15
    assert set_Right_most_Unset_Bit(15) == 15
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
