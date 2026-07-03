import sys
from solution import *
try:
    assert remove_spaces("a b c") == "abc"
    assert remove_spaces("1 2 3") == "123"
    assert remove_spaces(" b c") == "bc"
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
