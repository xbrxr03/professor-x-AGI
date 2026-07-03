import sys
from solution import *
try:
    assert Check_Vow('corner','AaEeIiOoUu') == 2
    assert Check_Vow('valid','AaEeIiOoUu') == 2
    assert Check_Vow('true','AaEeIiOoUu') ==2
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
