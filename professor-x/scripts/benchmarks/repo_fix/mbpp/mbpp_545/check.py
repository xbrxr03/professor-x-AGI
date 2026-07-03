import sys
from solution import *
try:
    assert toggle_F_and_L_bits(10) == 3
    assert toggle_F_and_L_bits(15) == 6
    assert toggle_F_and_L_bits(20) == 5
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
