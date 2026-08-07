from pkg.registry import resolve_case


def dispatch_case(kind, a, b):
    handler = resolve_case(kind)
    return handler(a, b)
