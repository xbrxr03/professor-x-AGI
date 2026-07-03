import sys
from solution import *
try:
    assert remove_negs([1,-2,3,-4]) == [1,3]
    assert remove_negs([1,2,3,-4]) == [1,2,3]
    assert remove_negs([4,5,-6,7,-8]) == [4,5,7]
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
