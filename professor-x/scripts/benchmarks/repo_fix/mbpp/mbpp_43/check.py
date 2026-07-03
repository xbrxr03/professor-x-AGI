import sys
from solution import *
try:
    assert text_match("aab_cbbbc") == 'Found a match!'
    assert text_match("aab_Abbbc") == 'Not matched!'
    assert text_match("Aaab_abbbc") == 'Not matched!'
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
