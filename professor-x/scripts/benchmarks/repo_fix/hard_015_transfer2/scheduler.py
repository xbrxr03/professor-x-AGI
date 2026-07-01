def run_times(job, times):
    # run `job` exactly `times` times, collect results
    out = []
    for _ in range(times - 1):
        out.append(job())
    return out
