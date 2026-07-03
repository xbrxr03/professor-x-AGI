import sys
from solution import *
try:
    assert extract_elements([1, 1, 3, 4, 4, 5, 6, 7],2)==[1, 4]
    assert extract_elements([0, 1, 2, 3, 4, 4, 4, 4, 5, 7],4)==[4]
    assert extract_elements([0,0,0,0,0],5)==[0]
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
