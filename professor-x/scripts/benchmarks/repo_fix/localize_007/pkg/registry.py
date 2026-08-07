from pkg.kinds import ANNUAL, DAILY, INVOICE, MARGIN, MONTHLY, NET, ORDER, PAYOUT, REFUND, WEEKLY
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
    ANNUAL: op_annual,
    DAILY: op_daily,
    INVOICE: op_invoice,
    MARGIN: op_margin,
    MONTHLY: op_monthly,
    NET: op_net,
    ORDER: op_order,
    PAYOUT: op_payout,
    REFUND: op_refund,
    WEEKLY: op_weekly,
}


def resolve_case(kind):
    return HANDLERS[kind]
