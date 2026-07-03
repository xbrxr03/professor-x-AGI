import sys
from solution import *
try:
    assert fill_spaces('Boult Curve Wireless Neckband') == 'Boult:Curve:Wireless:Neckband'
    assert fill_spaces('Stereo Sound Sweatproof') == 'Stereo:Sound:Sweatproof'
    assert fill_spaces('Probass Curve Audio') == 'Probass:Curve:Audio'
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
