from pkg.tag_table import MODULE_TAGS


def resolve_module_tag(handler_idx):
    return MODULE_TAGS[handler_idx - 1]
