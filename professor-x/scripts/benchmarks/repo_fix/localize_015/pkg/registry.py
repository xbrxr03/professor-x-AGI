from pkg.dispatch import resolve_slot
from pkg.selector import ORDER
from pkg.slots import SLOT_NAMES


def resolve_case(kind):
    slot_idx = ORDER.index(kind)
    return resolve_slot(SLOT_NAMES[slot_idx])
