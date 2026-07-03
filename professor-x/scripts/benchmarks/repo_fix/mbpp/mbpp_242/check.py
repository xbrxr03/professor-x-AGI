import sys
from solution import *
try:
    assert count_charac("python programming")==18
    assert count_charac("language")==8
    assert count_charac("words")==5
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
