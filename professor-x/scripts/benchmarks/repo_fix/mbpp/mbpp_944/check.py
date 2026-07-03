import sys
from solution import *
try:
    assert num_position("there are 70 flats in this apartment")==10
    assert num_position("every adult have 32 teeth")==17
    assert num_position("isha has 79 chocolates in her bag")==9
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
