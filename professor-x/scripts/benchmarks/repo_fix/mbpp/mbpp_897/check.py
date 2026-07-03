import sys
from solution import *
try:
    assert is_Word_Present("machine learning","machine") == True
    assert is_Word_Present("easy","fun") == False
    assert is_Word_Present("python language","code") == False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
