import sys
from solution import *
try:
    assert max_occurrences([1,2,3,1,2,3,12,4,2]) ==  2
    assert max_occurrences([1,2,6,7,0,1,0,1,0]) == 1,0
    assert max_occurrences([1,2,3,1,2,4,1]) == 1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
