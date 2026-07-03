import sys
from solution import *
try:
    assert search_literal('python','python programming language')==(0,6)
    assert search_literal('programming','python programming language')==(7,18)
    assert search_literal('language','python programming language')==(19,27)
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
