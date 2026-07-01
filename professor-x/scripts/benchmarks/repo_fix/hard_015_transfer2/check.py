import sys
from service import execute
try:
    calls = []
    execute(lambda: calls.append(1), 4)
    assert len(calls) == 4
    print('ok'); sys.exit(0)
except AssertionError:
    print('FAIL'); sys.exit(1)
