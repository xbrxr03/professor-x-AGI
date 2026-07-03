import sys
from solution import *
try:
    assert neg_count([-1,-2,3,-4,-5]) == 4
    assert neg_count([1,2,3]) == 0
    assert neg_count([1,2,-3,-10,20]) == 2
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
