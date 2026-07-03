import sys
from solution import *
try:
    assert find_k_product([(5, 6, 7), (1, 3, 5), (8, 9, 19)], 2) == 665
    assert find_k_product([(6, 7, 8), (2, 4, 6), (9, 10, 20)], 1) == 280
    assert find_k_product([(7, 8, 9), (3, 5, 7), (10, 11, 21)], 0) == 210
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
