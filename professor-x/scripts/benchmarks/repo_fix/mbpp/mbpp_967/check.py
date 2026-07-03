import sys
from solution import *
try:
    assert check("SEEquoiaL") == 'accepted'
    assert check('program') == "not accepted"
    assert check('fine') == "not accepted"
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
