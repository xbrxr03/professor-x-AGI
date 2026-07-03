import sys
from solution import *
try:
    assert remove_extra_char('**//Google Android// - 12. ') == 'GoogleAndroid12'
    assert remove_extra_char('****//Google Flutter//*** - 36. ') == 'GoogleFlutter36'
    assert remove_extra_char('**//Google Firebase// - 478. ') == 'GoogleFirebase478'
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
