from pkg.ops.annual_total import apply_annual_total
from pkg.ops.daily_total import apply_daily_total
from pkg.ops.invoice_total import apply_invoice_total
from pkg.ops.margin_total import apply_margin_total
from pkg.ops.monthly_total import apply_monthly_total
from pkg.ops.net_total import apply_net_total
from pkg.ops.order_total import apply_order_total
from pkg.ops.payout_total import apply_payout_total
from pkg.ops.refund_total import apply_refund_total
from pkg.ops.weekly_total import apply_weekly_total


def pick_invoice_total(a, b):
    return apply_invoice_total(a, b)
