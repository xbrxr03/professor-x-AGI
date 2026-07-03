import sys
from solution import *
try:
    assert check_email("ankitrai326@gmail.com") == 'Valid Email'
    assert check_email("my.ownsite@ourearth.org") == 'Valid Email'
    assert check_email("ankitaoie326.com") == 'Invalid Email'
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
