import sys
from solution import *
try:
    assert sum_column( [[1,2,3,2],[4,5,6,2],[7,8,9,5],],0)==12
    assert sum_column( [[1,2,3,2],[4,5,6,2],[7,8,9,5],],1)==15
    assert sum_column( [[1,2,3,2],[4,5,6,2],[7,8,9,5],],3)==9
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
