import sys
from solution import *
try:
    assert sum_Of_Subarray_Prod([1,2,3],3) == 20
    assert sum_Of_Subarray_Prod([1,2],2) == 5
    assert sum_Of_Subarray_Prod([1,2,3,4],4) == 84
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
