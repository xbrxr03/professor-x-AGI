import sys
from solution import *
try:
    assert check_k_elements([(4, 4), (4, 4, 4), (4, 4), (4, 4, 4, 4), (4, )], 4) == True
    assert check_k_elements([(7, 7, 7), (7, 7)], 7) == True
    assert check_k_elements([(9, 9), (9, 9, 9, 9)], 7) == False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
