import sys
from solution import *
try:
    assert text_match_two_three("ac")==('Not matched!')
    assert text_match_two_three("dc")==('Not matched!')
    assert text_match_two_three("abbbba")==('Found a match!')
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
