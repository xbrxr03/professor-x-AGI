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
    101: op_annual,
    102: op_daily,
    103: op_margin,
    104: op_monthly,
    105: op_net,
    106: op_order,
    107: op_invoice,
    108: op_payout,
    109: op_refund,
    110: op_weekly,
}


def resolve_case(kind):
    return HANDLERS[kind]
