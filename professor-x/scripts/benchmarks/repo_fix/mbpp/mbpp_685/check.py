import sys
from solution import *
try:
    assert sum_Of_Primes(10) == 17
    assert sum_Of_Primes(20) == 77
    assert sum_Of_Primes(5) == 10
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
