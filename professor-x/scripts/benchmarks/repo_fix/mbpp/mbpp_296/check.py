import sys
from solution import *
try:
    assert get_Inv_Count([1,20,6,4,5],5) == 5
    assert get_Inv_Count([1,2,1],3) == 1
    assert get_Inv_Count([1,2,5,6,1],5) == 3
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
