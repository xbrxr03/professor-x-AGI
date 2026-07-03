import sys
from solution import *
try:
    assert min_coins([9, 6, 5, 1] ,4,11)==2
    assert min_coins([4,5,6,7,8,9],6,9)==1
    assert min_coins([1, 2, 3],3,4)==2
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
