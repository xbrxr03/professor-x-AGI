import sys
from solution import *
try:
    assert count_ways(2) == 3
    assert count_ways(8) == 153
    assert count_ways(12) == 2131
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
