import sys
from solution import *
try:
    assert even_bit_toggle_number(10) == 15
    assert even_bit_toggle_number(20) == 1
    assert even_bit_toggle_number(30) == 11
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
