import sys
from solution import *
try:
    assert parallelogram_area(10,20)==200
    assert parallelogram_area(15,20)==300
    assert parallelogram_area(8,9)==72
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
