import sys
from solution import *
try:
    assert sum_even_odd([1,3,5,7,4,1,6,8])==5
    assert sum_even_odd([1,2,3,4,5,6,7,8,9,10])==3
    assert sum_even_odd([1,5,7,9,10])==11
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
