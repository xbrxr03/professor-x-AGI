import sys
from solution import *
try:
    assert check_isosceles(6,8,12)==False 
    assert check_isosceles(6,6,12)==True
    assert check_isosceles(6,16,20)==False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
