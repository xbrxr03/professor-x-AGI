import sys
from solution import *
try:
    assert find_char_long('Please move back to stream') == ['Please', 'move', 'back', 'stream']
    assert find_char_long('Jing Eco and Tech') == ['Jing', 'Tech']
    assert find_char_long('Jhingai wulu road Zone 3') == ['Jhingai', 'wulu', 'road', 'Zone']
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
