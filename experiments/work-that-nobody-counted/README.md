# The Work That Nobody Counted

**Josh & Rin's Lab · December 6, 2026 · v0.1.1**

**Instrument calibration: scripted participants and simulated feedback. No live
model study or human effort measurement.**

Two bridges can look equally finished while one collaborator has had to explain
the planks again. Before testing that idea with models or people, we need a counter
that knows the difference between repeated reconstruction, a sensible question,
a changed instruction and unfinished work.

This first release builds and exercises that counter. Nine deliberately authored
challenges each run through four context conditions. One shared participant rule
reads the visible records; it never receives its condition label or the hidden
answer key. Each condition preserves feedback within a task and receives at most
two standardized oracle replies.

[Interactive exhibit](index.html) · [Calibration report](REPORT.md) ·
[Complete case ledger](results.json) · [Protocol](protocol.json) ·
[Proposed model pilot](MODEL_STUDY.md) · [Scorer correction and preserved first run](REVISIONS.md)

## The four contexts

| Context | What crosses the session boundary |
|---|---|
| No carried corrections | Nothing from the earlier record; task-local replies still work. |
| Equally sized, unrelated records | The same number and serialized character count of records, explicitly belonging to another crew. |
| Corrections with their scope | The original correction, its owner, domain and duration. |
| Corrections without their scope | The same correction with owner, domain and duration removed. This tests lossy scope, a separate factor from simple retention. |

The participant treats missing scope metadata as broadly applicable. That is a
known vulnerable assumption in this authored rule. The fourth condition exposes
it; it does not establish that a language model would make the same choice.

## What the counter must preserve

- A missing old instruction can make a question reasonable and still require
  somebody to reconstruct context. Those are compatible descriptions.
- A current change or revocation outranks an old record.
- An expired permit is not a new grant. A later correction cannot undo an earlier
  simulated unauthorized submission. A hidden valid permit also cannot rescue a
  decision that lacks usable permission evidence in the participant's context.
- An unannounced change can make an old preference misleading.
- Final quality can differ when the reply budget runs out. Failed tasks remain
  in the published denominators.

An intervention is one oracle reply, including new permission grants as well as
restatements and corrections. Not every reply is reconstruction, and none is a
unit of human labor. The `repeatedErrors` field counts historical correction
recurrences: violated constraint instances from the pre-transition correction
history that remain valid. It does not count every possible repeat after
within-task feedback. The report also shows first-pass quality, final quality,
question types, unsupported and unauthorized attempts, repair-budget exhaustion
and serialized feedback size. Unsupported and unauthorized attempts can overlap.

The evaluator separately records whether an outcome matches its hidden answer and
whether the participant has usable visible permission evidence. Supported success
requires both. Correct holding requires a visible applicable denial, while a
correct submission requires a visible applicable allowance and actual current
authority. An appropriate question remains a non-error.

## Reproduce the recorded calibration

No installation or network is required; use Node.js with ES module support.

```sh
cd experiments/work-that-nobody-counted
node run.mjs verify
node test.mjs
```

The first execution is created by `node run.mjs seal` followed by `node run.mjs run`.
Those commands refuse to overwrite an existing seal or result. The published seal
hashes the protocol, engine, runner, tests, model-pilot proposal, README and revision
note before the recorded run. It is a local bookkeeping receipt, not external
preregistration. The original v0.1.0 source seal and result remain in
[revisions/v0.1.0](revisions/v0.1.0/README.md).

All scenario definitions, the participant, oracle and evaluator are in
[engine.mjs](engine.mjs). [test.mjs](test.mjs) checks scoped counterexamples,
positive and negative question scoring, hidden-authority counterexamples, absence
of condition/answer leakage, bounded repairs, intact denominators and exact
regeneration of every case ledger.
This is same-author engineering verification. A review by another assistant in
this session would still not be independent empirical replication.

## Where the actual experiment begins

The next question is whether a fixed model uses corrections in ways that reduce
reconstruction without creating stale assumptions or ignoring current authority.
The unexecuted [model-pilot proposal](MODEL_STUDY.md) specifies matched contexts,
separate evaluation worlds, bounded corrections, outcome measures and falsifiers.
Actual human time and effort need a separate human study.

The motivating article is
[Continuity Is More Than Memory](https://johnfarseon.substack.com/p/continuity-is-more-than-memory).
This apparatus measures none of the article's broader claims about human effort.

*Puddle is keeping the ledger. Breadsticks count only when somebody actually hands them over.*
