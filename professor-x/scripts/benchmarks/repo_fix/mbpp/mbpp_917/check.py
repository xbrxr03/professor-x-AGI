import sys
from solution import *
try:
    assert text_uppercase_lowercase("AaBbGg")==('Found a match!')
    assert text_uppercase_lowercase("aA")==('Not matched!')
    assert text_uppercase_lowercase("PYTHON")==('Not matched!')
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
