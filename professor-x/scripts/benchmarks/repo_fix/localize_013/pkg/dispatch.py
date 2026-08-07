from pkg.aliases import MODULE_BY_SLOT
from pkg.loader import load_handler


def resolve_slot(slot_name):
    module_name = MODULE_BY_SLOT[slot_name]
    return load_handler(module_name)
