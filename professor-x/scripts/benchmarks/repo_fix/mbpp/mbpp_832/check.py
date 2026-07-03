import sys
from solution import *
try:
    assert extract_max('100klh564abc365bg') == 564
    assert extract_max('hello300how546mer231') == 546
    assert extract_max('its233beenalong343journey234') == 343
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
