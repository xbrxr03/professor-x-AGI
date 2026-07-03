import sys
from solution import *
try:
    assert wind_chill(120,35)==40
    assert wind_chill(40,70)==86
    assert wind_chill(10,100)==116
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
