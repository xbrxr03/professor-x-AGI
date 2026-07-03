import sys
from solution import *
try:
    assert sort_String("cba") == "abc"
    assert sort_String("data") == "aadt"
    assert sort_String("zxy") == "xyz"
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
