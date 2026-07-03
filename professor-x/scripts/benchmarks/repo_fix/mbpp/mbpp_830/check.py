import sys
from solution import *
try:
    assert round_up(123.01247,0)==124
    assert round_up(123.01247,1)==123.1
    assert round_up(123.01247,2)==123.02
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
