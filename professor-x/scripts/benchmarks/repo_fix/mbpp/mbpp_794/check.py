import sys
from solution import *
try:
    assert text_starta_endb("aabbbb")==('Found a match!')
    assert text_starta_endb("aabAbbbc")==('Not matched!')
    assert text_starta_endb("accddbbjjj")==('Not matched!')
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
