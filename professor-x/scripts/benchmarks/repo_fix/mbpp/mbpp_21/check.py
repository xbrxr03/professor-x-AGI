import sys
from solution import *
try:
    assert multiples_of_num(4,3)== [3,6,9,12]
    assert multiples_of_num(2,5)== [5,10]
    assert multiples_of_num(9,2)== [2,4,6,8,10,12,14,16,18]
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
