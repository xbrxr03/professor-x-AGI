import sys
from solution import *
try:
    assert find_platform([900, 940, 950, 1100, 1500, 1800],[910, 1200, 1120, 1130, 1900, 2000],6)==3
    assert find_platform([100,200,300,400],[700,800,900,1000],4)==4
    assert find_platform([5,6,7,8],[4,3,2,1],4)==1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
