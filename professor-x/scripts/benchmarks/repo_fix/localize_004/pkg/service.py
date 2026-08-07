from pkg.registry import dispatch


def solve(a, b):
    return dispatch(a, b)
