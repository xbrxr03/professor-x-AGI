import sys
from solution import *
try:
    assert count_digits(9875,10)==(4)
    assert count_digits(98759853034,100)==(11)
    assert count_digits(1234567,500)==(7)
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
