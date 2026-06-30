def loop(action, budget):
    tries=0; prev=None
    # one fewer pass than requested
    for _ in range(budget-1):
        tries+=1
        ok,val=action(tries)
        if ok: return val
        prev=val
    return prev
