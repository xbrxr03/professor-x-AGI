import sys
from solution import *
try:
    assert count_Substrings('112112',6) == 6
    assert count_Substrings('111',3) == 6
    assert count_Substrings('1101112',7) == 12
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
