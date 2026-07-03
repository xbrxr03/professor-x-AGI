import sys
from solution import *
try:
    assert dealnnoy_num(3, 4) == 129
    assert dealnnoy_num(3, 3) == 63
    assert dealnnoy_num(4, 5) == 681
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
