import sys
from solution import *
try:
    assert split_Arr([12,10,5,6,52,36],6,2) == [5,6,52,36,12,10]
    assert split_Arr([1,2,3,4],4,1) == [2,3,4,1]
    assert split_Arr([0,1,2,3,4,5,6,7],8,3) == [3,4,5,6,7,0,1,2]
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
