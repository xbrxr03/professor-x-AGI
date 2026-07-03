import sys
from solution import *
try:
    assert max_of_three(10,20,30)==30
    assert max_of_three(55,47,39)==55
    assert max_of_three(10,49,30)==49
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
