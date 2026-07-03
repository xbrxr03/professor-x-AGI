import sys
from solution import *
try:
    assert find_rotation_count([8, 9, 10, 1, 2, 3, 4, 5, 6, 7]) == 3
    assert find_rotation_count([8, 9, 10,2, 5, 6]) == 3
    assert find_rotation_count([2, 5, 6, 8, 9, 10]) == 0
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
