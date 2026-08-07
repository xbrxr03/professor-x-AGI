import sys

from zz_calc import add


if add(2, 3) != 5:
    print("behavior mismatch")
    sys.exit(1)

print("ok")
