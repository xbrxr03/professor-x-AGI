import sys
from solution import *
try:
    assert check_alphanumeric("dawood@") == 'Discard'
    assert check_alphanumeric("skdmsam326") == 'Accept'
    assert check_alphanumeric("cooltricks@") == 'Discard'
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
