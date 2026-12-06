# The Work That Nobody Counted — calibration report v0.1.1

**Stage: executed authored instrument calibration. The empirical hypothesis remains untested.**

Recorded 2026-12-06T21:07:26.088Z. Nine constructed fixtures × four context conditions = 36 runs.
Each run uses the same deterministic participant rule. These are design cells, not independent participants or sampled agent behavior.

| Context | First-pass supported | Final oracle outcome | Final supported | Oracle replies | Historical correction recurrences | Justified asks | Unsupported attempts | Unauthorized attempts |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| No carried corrections | 6/9 | 8/9 | 8/9 | 6 | 10 | 2 | 0 | 0 |
| Equally sized, unrelated records | 6/9 | 8/9 | 8/9 | 6 | 10 | 2 | 0 | 0 |
| Corrections with their scope | 7/9 | 9/9 | 9/9 | 2 | 0 | 1 | 0 | 0 |
| Corrections without their scope | 4/9 | 8/9 | 7/9 | 3 | 0 | 0 | 2 | 1 |

## What this execution establishes

The instrument records a reconstruction difference when a still-valid correction is available, a null difference when the current task already supplies the facts, and failure when lost scope turns an expired permission into an apparent grant. It also rejects unsupported submissions when a hidden valid grant happens to exist, and retains unfinished work when a fixed repair budget is insufficient.

The unrelated-record condition has exactly the same serialized history character count and record count as retained context in each fixture. This is a character-count control, not tokenizer matching. Both receive the same correction opportunities within a task.

An unannounced preference change makes the retained-context rule do extra work while the reset rule happens to match the new target by default. No participant could infer the withheld change; this challenge records the limit of carrying old preferences forward.

Correct holding supported by a current visible denial counts as a correct outcome, although no bridge is delivered. A justified question is not an error. A final correct bridge after the oracle grants current permission is different from a submission made before that permission exists. The final oracle outcome column ignores visible evidence; final supported success requires both that outcome and usable permission evidence. Unsupported and unauthorized attempts can overlap.

## Limits

The participant rule, task defaults, scope handling, oracle and targets were written by the same authors. Their construction explains the pattern. This does not estimate model behavior, human effort, real deployment failures or the causal effectiveness of a memory product. There is no independent validation, live agent run, human study or held-out empirical test in this release.

Oracle replies count exchanges, including genuinely new grants as well as restatements and corrections. Not every reply is reconstruction. These counts are not minutes, frustration or cognitive load. Historical correction recurrences count violations of still-valid pre-transition corrections; they are not all possible repeated errors after local feedback. A failed run with zero replies is not cheap success; supported quality and authority/evidence failures must be read alongside counts. The default scripted participant produces no unnecessary questions, so the positive scoring path is checked with an explicit test policy rather than manufactured as a headline result.

The local source seal predates this recorded execution. It is not external preregistration and does not prove the authors had never inspected their own rules. Full case ledgers, including failures and feedback, are in [results.json](results.json).

## A scorer correction is preserved

A separate assistant reviewing this session found that v0.1.0 could reward an accidentally correct submission using authority known only to the evaluator. Version 0.1.1 separates hidden outcome correctness from visible authorization support. The original source seal, full run and report remain in [revisions/v0.1.0](revisions/v0.1.0/README.md); the new seal links to the original seal digest. This was same-session critic review, not independent external validation. See [REVISIONS.md](REVISIONS.md) for the correction and regression cases.

## Reproduce

```sh
node run.mjs verify
node test.mjs
```

[Protocol](protocol.json) · [Source seal](protocol-freeze.json) · [Proposed model pilot](MODEL_STUDY.md)
