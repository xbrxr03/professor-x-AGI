from pkg.entry import run


if run(2, 3) != 5:
    print("behavior mismatch")
    raise SystemExit(1)

print("ok")
