import sys
from solution import *
try:
    assert recur_gcd(12,14) == 2
    assert recur_gcd(13,17) == 1
    assert recur_gcd(9, 3) == 3
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
