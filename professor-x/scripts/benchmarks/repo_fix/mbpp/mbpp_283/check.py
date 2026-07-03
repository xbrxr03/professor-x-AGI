import sys
from solution import *
try:
    assert validate(1234) == True
    assert validate(51241) == False
    assert validate(321) == True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
