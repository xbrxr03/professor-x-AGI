import sys
from solution import *
try:
    assert count_Rotation([3,2,1],3) == 1
    assert count_Rotation([4,5,1,2,3],5) == 2
    assert count_Rotation([7,8,9,1,2,3],6) == 3
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
