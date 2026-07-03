import sys
from solution import *
try:
    assert min_difference([(3, 5), (1, 7), (10, 3), (1, 2)]) == 1
    assert min_difference([(4, 6), (12, 8), (11, 4), (2, 13)]) == 2
    assert min_difference([(5, 17), (3, 9), (12, 5), (3, 24)]) == 6
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
