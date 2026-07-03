import sys
from solution import *
try:
    assert check_IP("192.168.0.1") == 'Valid IP address'
    assert check_IP("110.234.52.124") == 'Valid IP address'
    assert check_IP("366.1.2.2") == 'Invalid IP address'
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
