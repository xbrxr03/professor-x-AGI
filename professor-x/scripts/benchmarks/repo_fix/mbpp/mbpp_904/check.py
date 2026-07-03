import sys
from solution import *
try:
    assert even_num(13.5)==False
    assert even_num(0)==True
    assert even_num(-9)==False
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
