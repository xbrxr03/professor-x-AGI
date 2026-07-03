import sys
from solution import *
try:
    assert anagram_lambda(["bcda", "abce", "cbda", "cbea", "adcb"],"abcd")==['bcda', 'cbda', 'adcb']
    assert anagram_lambda(["recitals"," python"], "articles" )==["recitals"]
    assert anagram_lambda([" keep"," abcdef"," xyz"]," peek")==[" keep"]
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
