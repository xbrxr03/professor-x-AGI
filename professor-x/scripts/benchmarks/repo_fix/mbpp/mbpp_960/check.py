import sys
from solution import *
try:
    assert get_noOfways(4)==3
    assert get_noOfways(3)==2
    assert get_noOfways(5)==5
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
