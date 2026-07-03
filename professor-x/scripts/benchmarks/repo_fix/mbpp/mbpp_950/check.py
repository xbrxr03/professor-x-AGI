import sys
from solution import *
try:
    assert chinese_zodiac(1997)==('Ox')
    assert chinese_zodiac(1998)==('Tiger')
    assert chinese_zodiac(1994)==('Dog')
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
