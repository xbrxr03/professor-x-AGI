import sys
from solution import *
try:
    assert count_char("Python",'o')==1
    assert count_char("little",'t')==2
    assert count_char("assert",'s')==2
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
