import sys
from solution import *
try:
    assert frequency_Of_Largest(5,[1,2,3,4,4]) == 2
    assert frequency_Of_Largest(3,[5,6,5]) == 1
    assert frequency_Of_Largest(4,[2,7,7,7]) == 3
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
