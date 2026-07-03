import sys
from solution import *
try:
    assert odd_bit_set_number(10) == 15
    assert odd_bit_set_number(20) == 21
    assert odd_bit_set_number(30) == 31
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
