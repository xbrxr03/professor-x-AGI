import sys
from solution import *
try:
    assert are_Equal([1,2,3],[3,2,1],3,3) == True
    assert are_Equal([1,1,1],[2,2,2],3,3) == False
    assert are_Equal([8,9],[4,5,6],2,3) == False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
