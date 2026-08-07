from pkg.service import dispatch_case


def run_case(kind, a, b):
    return dispatch_case(kind, a, b)
