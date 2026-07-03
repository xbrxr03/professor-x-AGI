import sys
from solution import *
try:
    assert find_missing([1,2,3,5],4) == 4
    assert find_missing([1,3,4,5],4) == 2
    assert find_missing([1,2,3,5,6,7],5) == 4
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
