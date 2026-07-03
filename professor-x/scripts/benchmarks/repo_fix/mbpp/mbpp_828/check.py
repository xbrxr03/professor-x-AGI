import sys
from solution import *
try:
    assert count_alpha_dig_spl("abc!@#123")==(3,3,3)
    assert count_alpha_dig_spl("dgsuy@#$%&1255")==(5,4,5)
    assert count_alpha_dig_spl("fjdsif627348#%$^&")==(6,6,5)
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
