import sys
from solution import *
try:
    assert decreasing_trend([-4,-3,-2,-1]) == True
    assert decreasing_trend([1,2,3]) == True
    assert decreasing_trend([3,2,1]) == False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
