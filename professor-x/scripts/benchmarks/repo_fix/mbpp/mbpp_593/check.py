import sys
from solution import *
try:
    assert removezero_ip("216.08.094.196")==('216.8.94.196') 
    assert removezero_ip("12.01.024")==('12.1.24') 
    assert removezero_ip("216.08.094.0196")==('216.8.94.196') 
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
