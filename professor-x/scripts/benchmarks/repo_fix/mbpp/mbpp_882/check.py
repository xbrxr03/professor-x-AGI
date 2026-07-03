import sys
from solution import *
try:
    assert parallelogram_perimeter(10,20)==400
    assert parallelogram_perimeter(15,20)==600
    assert parallelogram_perimeter(8,9)==144
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
