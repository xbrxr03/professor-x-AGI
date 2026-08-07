from pkg.catalog import resolve_family
from pkg.indexes import resolve_handler_index
from pkg.loader import load_handler
from pkg.router import resolve_stage_for_slot
from pkg.tags import resolve_module_tag


def resolve_slot(slot_name):
    stage_key = resolve_stage_for_slot(slot_name)
    family = resolve_family(stage_key)
    handler_idx = resolve_handler_index(family)
    module_tag = resolve_module_tag(handler_idx)
    module_name = f"qx_{module_tag}"
    return load_handler(module_name)
