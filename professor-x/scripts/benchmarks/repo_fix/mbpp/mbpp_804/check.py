import sys
from solution import *
try:
    assert is_Product_Even([1,2,3],3) == True
    assert is_Product_Even([1,2,1,4],4) == True
    assert is_Product_Even([1,1],2) == False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
