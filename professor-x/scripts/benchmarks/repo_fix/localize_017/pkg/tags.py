TAG_BY_FAMILY = {
    "family_red": "ar",
    "family_teal": "dt",
    "family_gold": "gm",
    "family_sand": "mn",
    "family_lime": "nt",
    "family_cyan": "or",
    "family_blue": "bg",
    "family_white": "pt",
    "family_slate": "rf",
    "family_black": "wk",
}


def resolve_module_tag(family):
    return TAG_BY_FAMILY[family]
