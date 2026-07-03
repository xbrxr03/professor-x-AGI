import sys
from solution import *
try:
    assert does_Contain_B(1,7,3) == True
    assert does_Contain_B(1,-3,5) == False
    assert does_Contain_B(3,2,5) == False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
