import sys
from solution import *
try:
    assert largest_triangle(4,2)==10.392304845413264
    assert largest_triangle(5,7)==4.639421805988064
    assert largest_triangle(9,1)==105.2220865598093
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
