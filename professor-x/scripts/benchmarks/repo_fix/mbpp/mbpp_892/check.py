import sys
from solution import *
try:
    assert remove_spaces('python  program')==('python program')
    assert remove_spaces('python   programming    language')==('python programming language')
    assert remove_spaces('python                     program')==('python program')
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
