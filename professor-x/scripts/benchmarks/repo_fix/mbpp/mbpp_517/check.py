import sys
from solution import *
try:
    assert largest_pos([1,2,3,4,-1]) == 4
    assert largest_pos([0,1,2,-5,-1,6]) == 6
    assert largest_pos([0,0,1,0]) == 1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
