import sys
from solution import *
try:
    assert access_elements([2,3,8,4,7,9],[0,3,5]) == [2, 4, 9]
    assert access_elements([1, 2, 3, 4, 5],[1,2]) == [2,3]
    assert access_elements([1,0,2,3],[0,1]) == [1,0]
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
