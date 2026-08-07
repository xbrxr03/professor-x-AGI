from pkg.entry import run_invoice_total


if run_invoice_total(2, 3) != 5:
    print("behavior mismatch")
    raise SystemExit(1)

print("ok")
