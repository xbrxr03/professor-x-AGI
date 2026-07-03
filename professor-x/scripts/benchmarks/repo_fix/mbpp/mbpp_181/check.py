import sys
from solution import *
try:
    assert common_prefix(["tablets", "tables", "taxi", "tamarind"], 4) == 'ta'
    assert common_prefix(["apples", "ape", "april"], 3) == 'ap'
    assert common_prefix(["teens", "teenager", "teenmar"], 3) == 'teen'
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
