import sys
from solution import *
try:
    assert lcm(4,6) == 12
    assert lcm(15,17) == 255
    assert lcm(2,6) == 6
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
