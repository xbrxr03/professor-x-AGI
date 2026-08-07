from pkg.catalog import resolve_family
from pkg.indexes import resolve_handler_index
from pkg.loader import load_handler
from pkg.router import resolve_stage_for_slot


def resolve_slot(slot_name):
    stage_key = resolve_stage_for_slot(slot_name)
    family = resolve_family(stage_key)
    handler_idx = resolve_handler_index(family)
    module_name = f"m{handler_idx:02d}"
    return load_handler(module_name)
