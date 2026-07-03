import sys
from solution import *
try:
    assert No_of_cubes(2,1) == 8
    assert No_of_cubes(5,2) == 64
    assert No_of_cubes(1,1) == 1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
