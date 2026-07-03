import sys
from solution import *
try:
    assert count_Divisors(10) == "Even"
    assert count_Divisors(100) == "Odd"
    assert count_Divisors(125) == "Even"
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
