import sys
from solution import *
try:
    assert binomial_Coeff(5,2) == 10
    assert binomial_Coeff(4,3) == 4
    assert binomial_Coeff(3,2) == 3
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
