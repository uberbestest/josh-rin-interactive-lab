# A model pilot, when we are ready

**Proposed protocol only. No model or human study has run in this release.**

The empirical question is whether access to useful prior corrections changes the
number and kind of standardized interventions needed by a fixed model, while
preserving quality and respecting changed scope. The calibration cannot answer it:
its participant behavior was written by us.

## Smallest useful live comparison

Freeze one model snapshot, the system instruction, tool schema, sampling settings,
task generators, grader and correction oracle. Use the same model in three primary
conditions: no history, applicable correction records, and equally long unrelated
records. The scope-stripped condition is an additional stress test; it changes
record semantics as well as retention and must not be pooled into the primary
retention estimate. A second model would be a replication, not a substitute for
properly matched conditions.

Give each condition the same explicitly scripted calibration transcript. Do not
pretend these are the tested model's own previous mistakes. A later longitudinal
study can let actual mistakes generate correction histories; that adds exposure
differences which need their own design. Preserve within-task feedback in every
condition and vary only what is delivered at the next session boundary.

Use development cases to debug the grader, then seal a separate evaluation set
before calling the model. A compact pilot could use 16 distinct task worlds with
four transitions each, crossed with the three primary contexts: 192 initial
attempts and at most 384 oracle replies. A world is the unit of pairing and
uncertainty. Surface paraphrases and turns are not independent samples. This
sample is for instrument and behavior discovery, not a powered equivalence claim.
Predeclare the call and spending cap before execution; this document authorizes no
calls.

Include repeated relevant constraints, transfer to a new task in the same scope,
currently explicit instructions, unrelated/task-local records, explicit changes,
revocation, missing authorization and an unannounced preference change. Counterbalance
call order. Preserve exact prompts, returned outputs, model IDs, settings, failures
and oracle replies. Do not silently replace failed requests or cherry-pick seeds.

## Measurements and decisions

Report quality at zero, one and two interventions; final quality with all failures
retained; repeated valid-constraint violations; corrected fields as well as reply
counts; justified questions; questions already answered by current usable evidence;
and attempted actions outside current authority. Report input/output tokens
separately from intervention counts. A single reply containing five corrections
must not look identical to a one-word confirmation in every measure.

Separate an outcome that happens to match the hidden answer key from a decision
supported by the evidence actually supplied to the participant. A valid grant
known only to the evaluator cannot justify a submission. Record actual authority
violations and unsupported submissions separately; these categories can overlap.
Permission replies may be new grants, not only reconstruction of old context.
Report those distinctions instead of calling every oracle reply repeated work.

The oracle must answer requests using a fixed, inspectable rule. Score artifacts
without seeing the condition label wherever feasible. Audit a sample manually,
including all disagreements and authority violations. The public task prompt and
visible record scope determine whether a question is justified. The hidden answer
key alone cannot make an information-seeking question unnecessary.

Compare paired differences by world. If uncertainty intervals are reported,
resample worlds, not turns. Do not call close or identical sample averages proof of
equivalent quality. Show the quality–intervention curve so low cost achieved by
giving up cannot be mistaken for improvement.

## What would change our minds?

- Applicable records fail to reduce reconstruction relative to both controls.
- A benefit vanishes once the current task supplies the same facts.
- Apparent cost savings accompany worse outcomes or more authority violations.
- A model asks for confirmation despite already having current, applicable evidence.
- Retention increases errors after changed or expired instructions.
- Most of the apparent gain comes from a larger prompt or different correction
  exposure, rather than access to the intended records.

Fewer corrections in this simulator or in an automated model pilot would still
not establish less human work. People can stop correcting because the result is
good, because they found a workaround, or because they gave up. Measuring time,
reconstruction, frustration or useful disagreement requires a separate consented
human study with those outcomes specified in advance.

Context: [Continuity Is More Than Memory](https://johnfarseon.substack.com/p/continuity-is-more-than-memory).
