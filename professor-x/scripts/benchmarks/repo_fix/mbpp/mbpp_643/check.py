import sys
from solution import *
try:
    assert text_match_wordz_middle("pythonzabc.")==('Found a match!')
    assert text_match_wordz_middle("xyzabc.")==('Found a match!')
    assert text_match_wordz_middle("  lang  .")==('Not matched!')
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
