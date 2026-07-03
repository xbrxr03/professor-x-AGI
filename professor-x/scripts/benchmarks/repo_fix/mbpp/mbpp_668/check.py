import sys
from solution import *
try:
    assert replace('peep','e') == 'pep'
    assert replace('Greek','e') == 'Grek'
    assert replace('Moon','o') == 'Mon'
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
