import sys
from solution import *
try:
    assert find_even_Pair([5,4,7,2,1],5) == 4
    assert find_even_Pair([7,2,8,1,0,5,11],7) == 9
    assert find_even_Pair([1,2,3],3) == 1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
