import sys
from solution import *
try:
    assert Total_Hamming_Distance(4) == 7
    assert Total_Hamming_Distance(2) == 3
    assert Total_Hamming_Distance(5) == 8
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
