import sys
from solution import *
try:
    assert No_of_Triangle(4,2) == 7
    assert No_of_Triangle(4,3) == 3
    assert No_of_Triangle(1,3) == -1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
