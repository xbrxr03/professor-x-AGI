import sys
from solution import *
try:
    assert find_ways(4) == 2
    assert find_ways(6) == 5
    assert find_ways(8) == 14
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
