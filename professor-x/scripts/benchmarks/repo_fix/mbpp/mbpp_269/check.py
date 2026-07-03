import sys
from solution import *
try:
    assert ascii_value('A')==65
    assert ascii_value('R')==82
    assert ascii_value('S')==83
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
