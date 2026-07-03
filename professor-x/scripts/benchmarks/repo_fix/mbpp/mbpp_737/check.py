import sys
from solution import *
try:
    assert check_str("annie") == 'Valid'
    assert check_str("dawood") == 'Invalid'
    assert check_str("Else") == 'Valid'
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
