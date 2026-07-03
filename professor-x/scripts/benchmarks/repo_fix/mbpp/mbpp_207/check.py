import sys
from solution import *
try:
    assert find_longest_repeating_subseq("AABEBCDD") == 3
    assert find_longest_repeating_subseq("aabb") == 2
    assert find_longest_repeating_subseq("aab") == 1
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
