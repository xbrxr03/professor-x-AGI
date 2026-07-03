import sys
from solution import *
try:
    assert second_frequent(['aaa','bbb','ccc','bbb','aaa','aaa']) == 'bbb'
    assert second_frequent(['abc','bcd','abc','bcd','bcd','bcd']) == 'abc'
    assert second_frequent(['cdma','gsm','hspa','gsm','cdma','cdma']) == 'gsm'
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
