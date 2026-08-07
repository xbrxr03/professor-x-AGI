FAMILY_BY_STAGE = {
    "gate_a1": "family_red",
    "gate_b2": "family_teal",
    "gate_c3": "family_gold",
    "gate_d4": "family_sand",
    "gate_e5": "family_lime",
    "gate_f6": "family_cyan",
    "gate_g7": "family_blue",
    "gate_h8": "family_white",
    "gate_i9": "family_slate",
    "gate_j0": "family_black",
}


def resolve_family(stage_key):
    return FAMILY_BY_STAGE[stage_key]
