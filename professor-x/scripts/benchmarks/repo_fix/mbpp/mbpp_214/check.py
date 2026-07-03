import sys
from solution import *
try:
    assert degree_radian(90)==5156.620156177409
    assert degree_radian(60)==3437.746770784939
    assert degree_radian(120)==6875.493541569878
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
