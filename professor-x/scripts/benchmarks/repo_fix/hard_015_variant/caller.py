import worker

def invoke(action, budget):
    return worker.loop(action, budget)
