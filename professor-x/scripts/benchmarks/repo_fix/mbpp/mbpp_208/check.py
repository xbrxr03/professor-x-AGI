import sys
from solution import *
try:
    assert is_decimal('123.11') == True
    assert is_decimal('0.21') == True
    assert is_decimal('123.1214') == False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
