import sys
from solution import *
try:
    assert rectangle_perimeter(10,20)==60
    assert rectangle_perimeter(10,5)==30
    assert rectangle_perimeter(4,2)==12
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
