from pkg.entry import run_case


if run_case(107, 2, 3) != 5:
    print("behavior mismatch")
    raise SystemExit(1)

print("ok")
