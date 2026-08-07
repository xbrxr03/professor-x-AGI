from pkg.ops.p01 import apply as slot_a
from pkg.ops.p02 import apply as slot_b
from pkg.ops.p03 import apply as slot_c
from pkg.ops.p04 import apply as slot_d
from pkg.ops.p05 import apply as slot_e
from pkg.ops.p06 import apply as slot_f
from pkg.ops.p07 import apply as slot_g
from pkg.ops.p08 import apply as slot_h
from pkg.ops.p09 import apply as slot_i
from pkg.ops.p10 import apply as slot_j

ORDER = [
    "annual",
    "daily",
    "margin",
    "monthly",
    "net",
    "order",
    "invoice",
    "payout",
    "refund",
    "weekly",
]

SLOTS = [
    slot_a,
    slot_b,
    slot_c,
    slot_d,
    slot_e,
    slot_f,
    slot_g,
    slot_h,
    slot_i,
    slot_j,
]


def resolve_case(kind):
    slot_idx = ORDER.index(kind)
    return SLOTS[slot_idx]
