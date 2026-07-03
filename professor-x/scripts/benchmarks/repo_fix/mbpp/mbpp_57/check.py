import sys
from solution import *
try:
    assert find_Max_Num([1,2,3],3) == 321
    assert find_Max_Num([4,5,6,1],4) == 6541
    assert find_Max_Num([1,2,3,9],4) == 9321
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
