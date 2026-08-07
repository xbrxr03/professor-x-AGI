from pkg.api import solve


if solve(2, 3) != 5:
    print("behavior mismatch")
    raise SystemExit(1)

print("ok")
