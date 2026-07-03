import sys
from solution import *
try:
    assert Sum_of_Inverse_Divisors(6,12) == 2
    assert Sum_of_Inverse_Divisors(9,13) == 1.44
    assert Sum_of_Inverse_Divisors(1,4) == 4
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
