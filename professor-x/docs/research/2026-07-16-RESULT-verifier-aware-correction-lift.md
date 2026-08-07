# Result: verifier-aware correction lifts the hard residual slice

Date: 2026-07-16

## Question

After localization, no-op rejection, and multi-file support were in place, was the next missing lever
still "better file finding", or did the focused-fix loop need a real post-verify correction stage after a
wrong patch?

## Change

Focused-fix now gets a bounded verifier-aware correction pass after a failed verify. Concretely:

- after the initial focused patch is applied and the verifier still fails, the harness re-prompts with the
  current verifier failure, the protected checker context, the current shortlisted source files, and the
  model's previous patch
- the correction loop prioritizes the files it already changed or selected, but can switch back to the
  rest of the shortlist if the first target was wrong
- unchanged correction replies are now rejected inside the correction loop too, so a failed patch does not
  consume its correction budget by echoing the already-patched repo back unchanged

I also tested two follow-on prompt-control refinements on top of the core correction stage:

1. surfacing verifier/source comment clues such as "must be evicted" and inline `# BUG:` markers
2. rejecting no-op replies inside the correction loop itself

## Measurement

I measured on a deliberately hard residual subset where focused-fix was still weak:

- `hard_001`
- `hard_003`
- `hard_005`
- `hard_009`

Model: `qwen3:8b-q4_K_M`  
Settings: `retries=0`, verified memory OFF

### Baseline before verifier-aware correction

- artifact: `artifacts/repo-fix/2026-07-16/repo-fix-222757-ee5b7dae.json`
- result: `pass@1 = 0.250 (1/4)`

Only `hard_005` passed.

### With one verifier-aware correction pass

- artifact: `artifacts/repo-fix/2026-07-16/repo-fix-223116-f32e076a.json`
- result: `pass@1 = 0.500 (2/4)`

This is a real capability lift. `hard_001` flipped red→green because the correction pass escaped a
wrong/no-op `pricing.py` answer and switched to the true behavior leaf in `discount.py`.

### Follow-on ablations on top of the correction stage

- two correction passes: `artifacts/repo-fix/2026-07-16/repo-fix-223307-a0f3bf62.json` → still `0.500`
- added verifier/source comment clues: `artifacts/repo-fix/2026-07-16/repo-fix-223719-ff624724.json` →
  still `0.500`
- added correction-loop no-op rejection: `artifacts/repo-fix/2026-07-16/repo-fix-223929-d28f13f0.json`
  → still `0.500`

So the first correction pass mattered; the later prompt-discipline refinements did not move the score
further on this slice.

## What the artifacts show

### `hard_001` is the proof that the correction stage is real

In the baseline artifact, the model effectively stayed stuck on the wrong file path. With the correction
stage enabled, the harness:

1. saw the initial attempt still fail
2. re-ran focused repair with the verifier failure and current shortlist
3. switched from the wrong/no-op path to `discount.py`
4. passed

That is exactly the behavior we wanted from a post-verify correction loop.

### `hard_009` is still model-limited, not loop-limited

The latest artifact shows the new `verify-correction-noop` phase actually firing. The model first echoed
the already-patched `validators.py`, then the harness forced a new answer, and the model changed the code
again. But the change was still semantically wrong: it kept rejecting `'+'` local parts and only rewrote
the domain condition.

So this residual is no longer blocked by a wasted correction slot; it is blocked by semantic diagnosis.

### `hard_003` is still a deeper edit-semantics miss

The model oscillates between `popitem(last=False)` and plain `popitem()` on a plain `dict`, which means it
still fails to reach the actual LRU behavior fix. That is not a localization problem, and it is not fixed
by extra retry budget alone.

## Conclusion

The new post-verify correction stage is worth keeping. It doubled the hard residual slice from `1/4` to
`2/4` under the same model and retry budget.

But the next bottleneck is now clearer:

- not "add more correction retries"
- not "surface more obvious comments"
- but "improve semantic edit strength after localization + verification"

That points the next harness work toward stronger edit levers and correction mechanisms, not more prompt
plumbing.

## Next

1. Keep the bounded verifier-aware correction pass.
2. Treat the remaining residuals as edit-semantics targets.
3. Push the next lever into stronger edit operators or semantic correction aids, not just more retries.
