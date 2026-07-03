import sys
from solution import *
try:
    assert replace_spaces('Jumanji The Jungle') == 'Jumanji_The_Jungle'
    assert replace_spaces('The Avengers') == 'The_Avengers'
    assert replace_spaces('Fast and Furious') == 'Fast_and_Furious'
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
