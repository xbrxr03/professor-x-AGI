import sys
from solution import *
try:
    assert tuple_to_set(('x', 'y', 'z') ) == {'y', 'x', 'z'}
    assert tuple_to_set(('a', 'b', 'c') ) == {'c', 'a', 'b'}
    assert tuple_to_set(('z', 'd', 'e') ) == {'d', 'e', 'z'}
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
