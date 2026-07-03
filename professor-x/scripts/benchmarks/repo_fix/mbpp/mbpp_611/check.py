import sys
from solution import *
try:
    assert max_of_nth([(5, 6, 7), (1, 3, 5), (8, 9, 19)], 2) == 19
    assert max_of_nth([(6, 7, 8), (2, 4, 6), (9, 10, 20)], 1) == 10
    assert max_of_nth([(7, 8, 9), (3, 5, 7), (10, 11, 21)], 1) == 11
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
