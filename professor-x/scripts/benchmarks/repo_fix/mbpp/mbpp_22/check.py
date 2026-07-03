import sys
from solution import *
try:
    assert find_first_duplicate(([1, 2, 3, 4, 4, 5]))==4
    assert find_first_duplicate([1, 2, 3, 4])==-1
    assert find_first_duplicate([1, 1, 2, 3, 3, 2, 2])==1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
