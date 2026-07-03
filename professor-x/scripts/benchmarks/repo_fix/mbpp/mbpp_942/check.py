import sys
from solution import *
try:
    assert check_element((4, 5, 7, 9, 3),  [6, 7, 10, 11]) == True
    assert check_element((1, 2, 3, 4),  [4, 6, 7, 8, 9]) == True
    assert check_element((3, 2, 1, 4, 5),  [9, 8, 7, 6]) == False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
