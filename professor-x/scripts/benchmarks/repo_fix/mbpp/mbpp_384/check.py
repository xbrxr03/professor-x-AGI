import sys
from solution import *
try:
    assert frequency_Of_Smallest(5,[1,2,3,4,3]) == 1
    assert frequency_Of_Smallest(7,[3,1,2,5,6,2,3]) == 1
    assert frequency_Of_Smallest(7,[3,3,6,3,7,4,9]) == 3
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
