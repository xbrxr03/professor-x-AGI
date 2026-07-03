import sys
from solution import *
try:
    assert even_bit_toggle_number(10) == 0
    assert even_bit_toggle_number(20) == 30
    assert even_bit_toggle_number(30) == 20
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
