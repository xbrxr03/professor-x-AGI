import sys
from solution import *
try:
    assert get_key({1:'python',2:'java'})==[1,2]
    assert get_key({10:'red',20:'blue',30:'black'})==[10,20,30]
    assert get_key({27:'language',39:'java',44:'little'})==[27,39,44]
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
