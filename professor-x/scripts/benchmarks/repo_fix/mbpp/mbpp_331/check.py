import sys
from solution import *
try:
    assert count_unset_bits(2) == 1
    assert count_unset_bits(4) == 2
    assert count_unset_bits(6) == 1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
