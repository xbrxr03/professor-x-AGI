import sys
from solution import *
try:
    assert gcd(12, 17) == 1
    assert gcd(4,6) == 2
    assert gcd(2,9) == 1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
