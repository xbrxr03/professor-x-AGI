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

SLOTS = {
    0: slot_a,
    1: slot_b,
    2: slot_c,
    3: slot_d,
    4: slot_e,
    5: slot_f,
    6: slot_g,
    7: slot_h,
    8: slot_i,
    9: slot_j,
}

INDEX_BY_KIND = {
    "annual": 0,
    "daily": 1,
    "margin": 2,
    "monthly": 3,
    "net": 4,
    "order": 5,
    "invoice": 6,
    "payout": 7,
    "refund": 8,
    "weekly": 9,
}


def resolve_case(kind):
    return SLOTS[INDEX_BY_KIND[kind]]
