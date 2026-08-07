from pkg.loader import load_handler
from pkg.router import resolve_stage_for_slot

MODULE_NAME_BY_STAGE = {
    "gate_a1": "m01",
    "gate_b2": "m02",
    "gate_c3": "m03",
    "gate_d4": "m04",
    "gate_e5": "m05",
    "gate_f6": "m06",
    "gate_g7": "m07",
    "gate_h8": "m08",
    "gate_i9": "m09",
    "gate_j0": "m10",
}


def resolve_slot(slot_name):
    stage_key = resolve_stage_for_slot(slot_name)
    module_name = MODULE_NAME_BY_STAGE[stage_key]
    return load_handler(module_name)
