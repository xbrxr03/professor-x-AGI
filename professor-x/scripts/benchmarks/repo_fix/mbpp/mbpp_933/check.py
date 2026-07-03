import sys
from solution import *
try:
    assert camel_to_snake('GoogleAssistant') == 'google_assistant'
    assert camel_to_snake('ChromeCast') == 'chrome_cast'
    assert camel_to_snake('QuadCore') == 'quad_core'
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
