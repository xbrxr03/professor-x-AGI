import sys
from solution import *
try:
    assert remove_multiple_spaces('Google      Assistant') == 'Google Assistant'
    assert remove_multiple_spaces('Quad      Core') == 'Quad Core'
    assert remove_multiple_spaces('ChromeCast      Built-in') == 'ChromeCast Built-in'
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
