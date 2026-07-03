import sys
from solution import *
try:
    assert lbs([0 , 8 , 4, 12, 2, 10 , 6 , 14 , 1 , 9 , 5 , 13, 3, 11 , 7 , 15]) == 7
    assert lbs([1, 11, 2, 10, 4, 5, 2, 1]) == 6
    assert lbs([80, 60, 30, 40, 20, 10]) == 5
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
