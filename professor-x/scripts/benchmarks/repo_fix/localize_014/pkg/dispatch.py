from pkg.loader import load_handler

STAGE_KEY_BY_SLOT = {
    "slot_a": "gate_a1",
    "slot_b": "gate_b2",
    "slot_c": "gate_c3",
    "slot_d": "gate_d4",
    "slot_e": "gate_e5",
    "slot_f": "gate_f6",
    "slot_g": "gate_g7",
    "slot_h": "gate_h8",
    "slot_i": "gate_i9",
    "slot_j": "gate_j0",
}

BUCKET_KEY_BY_STAGE = {
    "gate_a1": "rack_p1",
    "gate_b2": "rack_p2",
    "gate_c3": "rack_p3",
    "gate_d4": "rack_p4",
    "gate_e5": "rack_p5",
    "gate_f6": "rack_p6",
    "gate_g7": "rack_p7",
    "gate_h8": "rack_p8",
    "gate_i9": "rack_p9",
    "gate_j0": "rack_q0",
}

MODULE_KEY_BY_BUCKET = {
    "rack_p1": "unit_v1",
    "rack_p2": "unit_v2",
    "rack_p3": "unit_v3",
    "rack_p4": "unit_v4",
    "rack_p5": "unit_v5",
    "rack_p6": "unit_v6",
    "rack_p7": "unit_v7",
    "rack_p8": "unit_v8",
    "rack_p9": "unit_v9",
    "rack_q0": "unit_w0",
}

MODULE_NAME_BY_KEY = {
    "unit_v1": "m01",
    "unit_v2": "m02",
    "unit_v3": "m03",
    "unit_v4": "m04",
    "unit_v5": "m05",
    "unit_v6": "m06",
    "unit_v7": "m07",
    "unit_v8": "m08",
    "unit_v9": "m09",
    "unit_w0": "m10",
}


def resolve_slot(slot_name):
    stage_key = STAGE_KEY_BY_SLOT[slot_name]
    bucket_key = BUCKET_KEY_BY_STAGE[stage_key]
    module_key = MODULE_KEY_BY_BUCKET[bucket_key]
    module_name = MODULE_NAME_BY_KEY[module_key]
    return load_handler(module_name)
