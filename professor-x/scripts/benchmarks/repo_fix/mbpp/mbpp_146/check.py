import sys
from solution import *
try:
    assert ascii_value_string("python")==112
    assert ascii_value_string("Program")==80
    assert ascii_value_string("Language")==76
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
