import sys
from solution import *
try:
    assert maximum_product( [12, 74, 9, 50, 61, 41])==225700
    assert maximum_product([25, 35, 22, 85, 14, 65, 75, 25, 58])==414375
    assert maximum_product([18, 14, 10, 9, 8, 7, 9, 3, 2, 4, 1])==2520
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
