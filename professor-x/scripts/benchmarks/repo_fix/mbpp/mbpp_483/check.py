import sys
from solution import *
try:
    assert first_Factorial_Divisible_Number(10) == 5
    assert first_Factorial_Divisible_Number(15) == 5
    assert first_Factorial_Divisible_Number(5) == 4
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
