from pkg.ops.p01 import apply as op_annual
from pkg.ops.p02 import apply as op_daily
from pkg.ops.p03 import apply as op_margin
from pkg.ops.p04 import apply as op_monthly
from pkg.ops.p05 import apply as op_net
from pkg.ops.p06 import apply as op_order
from pkg.ops.p07 import apply as op_invoice
from pkg.ops.p08 import apply as op_payout
from pkg.ops.p09 import apply as op_refund
from pkg.ops.p10 import apply as op_weekly


HANDLERS = {
    "annual": op_annual,
    "daily": op_daily,
    "invoice": op_invoice,
    "margin": op_margin,
    "monthly": op_monthly,
    "net": op_net,
    "order": op_order,
    "payout": op_payout,
    "refund": op_refund,
    "weekly": op_weekly,
}


def resolve_case(kind):
    return HANDLERS[kind]
