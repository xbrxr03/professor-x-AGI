import sys
from solution import *
try:
    assert check_equilateral(6,8,12)==False 
    assert check_equilateral(6,6,12)==False
    assert check_equilateral(6,6,6)==True
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
