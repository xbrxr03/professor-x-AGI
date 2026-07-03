import sys
from solution import *
try:
    assert find_Extra([1,2,3,4],[1,2,3],3) == 3
    assert find_Extra([2,4,6,8,10],[2,4,6,8],4) == 4
    assert find_Extra([1,3,5,7,9,11],[1,3,5,7,9],5) == 5
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
