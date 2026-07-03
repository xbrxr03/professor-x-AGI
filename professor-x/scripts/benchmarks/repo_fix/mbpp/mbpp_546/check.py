import sys
from solution import *
try:
    assert last_occurence_char("hello world",'l')==10
    assert last_occurence_char("language",'g')==7
    assert last_occurence_char("little",'y')==None
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
