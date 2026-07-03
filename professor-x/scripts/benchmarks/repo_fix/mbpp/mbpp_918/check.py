import sys
from solution import *
try:
    assert coin_change([1, 2, 3],3,4)==4
    assert coin_change([4,5,6,7,8,9],6,9)==2
    assert coin_change([4,5,6,7,8,9],6,4)==1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
