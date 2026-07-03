import sys
from solution import *
try:
    assert min_of_two(10,20)==10
    assert min_of_two(19,15)==15
    assert min_of_two(-10,-20)==-20
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
