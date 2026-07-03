import sys
from solution import *
try:
    assert remove_duplicate("Python Exercises Practice Solution Exercises")==("Python Exercises Practice Solution")
    assert remove_duplicate("Python Exercises Practice Solution Python")==("Python Exercises Practice Solution")
    assert remove_duplicate("Python Exercises Practice Solution Practice")==("Python Exercises Practice Solution")
    print('ok'); sys.exit(0)
except AssertionError as e:
    print('FAIL', e); sys.exit(1)
except Exception as e:
    print('ERR', repr(e)); sys.exit(1)
