import sys
from solution import *
try:
    assert find_remainder([ 100, 10, 5, 25, 35, 14 ],6,11) ==9
    assert find_remainder([1,1,1],3,1) == 0
    assert find_remainder([1,2,1],3,2) == 0
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
