import sys
from solution import *
try:
    assert count_Unset_Bits(2) == 1
    assert count_Unset_Bits(5) == 4
    assert count_Unset_Bits(14) == 17
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
