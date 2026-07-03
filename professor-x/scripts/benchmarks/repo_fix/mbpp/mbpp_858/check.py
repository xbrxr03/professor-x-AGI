import sys
from solution import *
try:
    assert count_list([[0], [1, 3], [5, 7], [9, 11], [13, 15, 17]])==25
    assert count_list([[1, 3], [5, 7], [9, 11], [13, 15, 17]] )==16
    assert count_list([[2, 4], [[6,8], [4,5,8]], [10, 12, 14]])==9
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
