import sys
from solution import *
try:
    assert words_ae("python programe")==['ame']
    assert words_ae("python programe language")==['ame','anguage']
    assert words_ae("assert statement")==['assert', 'atement']
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
