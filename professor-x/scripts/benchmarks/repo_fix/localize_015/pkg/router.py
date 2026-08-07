SLOT_CHAIN = [
    "slot_a",
    "slot_b",
    "slot_c",
    "slot_d",
    "slot_e",
    "slot_f",
    "slot_g",
    "slot_h",
    "slot_i",
    "slot_j",
]

STAGE_KEYS = [
    "gate_a1",
    "gate_b2",
    "gate_c3",
    "gate_d4",
    "gate_e5",
    "gate_f6",
    "gate_g7",
    "gate_h8",
    "gate_i9",
    "gate_j0",
]


def resolve_stage_for_slot(slot_name):
    return STAGE_KEYS[SLOT_CHAIN.index(slot_name)]
