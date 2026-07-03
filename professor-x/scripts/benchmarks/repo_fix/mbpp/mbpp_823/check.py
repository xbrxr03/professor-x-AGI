import sys
from solution import *
try:
    assert check_substring("dreams for dreams makes life fun", "makes") == 'string doesnt start with the given substring'
    assert check_substring("Hi there how are you Hi alex", "Hi") == 'string starts with the given substring'
    assert check_substring("Its been a long day", "been") == 'string doesnt start with the given substring'
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
