import sys
from solution import *
try:
    assert super_seq("AGGTAB", "GXTXAYB", 6, 7) == 9
    assert super_seq("feek", "eke", 4, 3) == 5
    assert super_seq("PARRT", "RTA", 5, 3) == 6
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
