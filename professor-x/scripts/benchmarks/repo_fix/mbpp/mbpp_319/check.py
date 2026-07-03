import sys
from solution import *
try:
    assert find_long_word('Please move back to strem') == ['strem']
    assert find_long_word('4K Ultra HD streaming player') == ['Ultra']
    assert find_long_word('Streaming Media Player') == ['Media']
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
