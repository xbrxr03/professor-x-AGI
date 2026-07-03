import sys
from solution import *
try:
    assert dig_let("python")==(6,0)
    assert dig_let("program")==(7,0)
    assert dig_let("python3.0")==(6,2)
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
