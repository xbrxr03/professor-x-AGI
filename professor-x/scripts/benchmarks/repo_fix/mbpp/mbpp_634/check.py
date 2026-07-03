import sys
from solution import *
try:
    assert even_Power_Sum(2) == 272
    assert even_Power_Sum(3) == 1568
    assert even_Power_Sum(4) == 5664
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
