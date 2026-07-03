import sys
from solution import *
try:
    assert min_Ops([2,2,2,2],4,3) == 0
    assert min_Ops([4,2,6,8],4,3) == -1
    assert min_Ops([21,33,9,45,63],5,6) == 24
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
