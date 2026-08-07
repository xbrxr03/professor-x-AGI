from pkg.ops.p01 import apply as slot_101
from pkg.ops.p02 import apply as slot_102
from pkg.ops.p03 import apply as slot_103
from pkg.ops.p04 import apply as slot_104
from pkg.ops.p05 import apply as slot_105
from pkg.ops.p06 import apply as slot_106
from pkg.ops.p07 import apply as slot_107
from pkg.ops.p08 import apply as slot_108
from pkg.ops.p09 import apply as slot_109
from pkg.ops.p10 import apply as slot_110

ANNUAL = "annual"
DAILY = "daily"
INVOICE = "invoice"
MARGIN = "margin"
MONTHLY = "monthly"
NET = "net"
ORDER = "order"
PAYOUT = "payout"
REFUND = "refund"
WEEKLY = "weekly"

CASE_101 = "case_101"
CASE_102 = "case_102"
CASE_103 = "case_103"
CASE_104 = "case_104"
CASE_105 = "case_105"
CASE_106 = "case_106"
CASE_107 = "case_107"
CASE_108 = "case_108"
CASE_109 = "case_109"
CASE_110 = "case_110"

CASE_KEYS = {
    ANNUAL: CASE_101,
    DAILY: CASE_102,
    INVOICE: CASE_107,
    MARGIN: CASE_103,
    MONTHLY: CASE_104,
    NET: CASE_105,
    ORDER: CASE_106,
    PAYOUT: CASE_108,
    REFUND: CASE_109,
    WEEKLY: CASE_110,
}

HANDLERS = {
    CASE_101: slot_101,
    CASE_102: slot_102,
    CASE_103: slot_103,
    CASE_104: slot_104,
    CASE_105: slot_105,
    CASE_106: slot_106,
    CASE_107: slot_107,
    CASE_108: slot_108,
    CASE_109: slot_109,
    CASE_110: slot_110,
}


def resolve_case(kind):
    return HANDLERS[CASE_KEYS[kind]]
