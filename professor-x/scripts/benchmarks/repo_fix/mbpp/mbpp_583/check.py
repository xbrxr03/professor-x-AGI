import sys
from solution import *
try:
    assert catalan_number(10)==16796
    assert catalan_number(9)==4862
    assert catalan_number(7)==429
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
