import sys
from solution import *
try:
    assert int_to_roman(1)==("I")
    assert int_to_roman(50)==("L")
    assert int_to_roman(4)==("IV")
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
