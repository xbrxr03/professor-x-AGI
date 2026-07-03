import sys
from solution import *
try:
    assert Check_Solution(1,3,2) == "Yes"
    assert Check_Solution(1,2,3) == "No"
    assert Check_Solution(1,-5,6) == "No"
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
