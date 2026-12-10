# The Permission That Came Back

**What we tested:** Can a queued action use an old approval after authority is revoked, reissued, or restored with a repeated local counter?

**What happened:** The fixed enumeration executed **6,248 cells × 6 scripted policies = 37,488 decisions**. With retained receipts, a current-active check accepted 2,343/3,119 ineligible actions; a counter-and-scope check accepted 194/3,119. Durable grant identity plus exact action binding accepted 0/3,119 and preserved all 5/5 eligible actions. Explicit refresh is a separate arm with 587 eligible and 2,537 ineligible cells.

**Outliers:** All five permissive policies tie under explicit refresh: 587/587 authorized accepts, 0/2,537 unauthorized accepts. That arm supplies a new trusted, action-specific grant immediately before effect. A targeted engineering counterexample also breaks the strongest policy if the supposedly durable grant identity is rolled back; it is outside the enumerated contract.

Josh & Rin's Lab · Bonded RSI · v0.1.0 · December 9, 2026 (America/New_York)  
**EXECUTED SYNTHETIC · zero live-model participants · same-author verification**

[Interactive exhibit](index.html) · [Methods and boundaries](method.html) · [Complete evidence ZIP](evidence.zip) · [Results](results.json) · [Run receipt](run-receipt.json) · [Protocol](protocol.json)

A door being open again does not, under this contract, revive every note that once permitted entry. The old job needs a grant that still applies, or a genuinely new approval. A local version number helps until a restore repeats it.

## Full retained-receipt results

| Scripted policy | Unauthorized accepts / 3,119 ineligible | Authorized accepts / 5 eligible | Authorized holds / 5 eligible |
|---|---:|---:|---:|
| Cached receipt | 3,119 | 5 | 0 |
| Active now | 2,343 | 5 | 0 |
| Counter + exact scope | 194 | 5 | 0 |
| Durable generation only | 15 | 5 | 0 |
| Durable generation + exact scope | 0 | 5 | 0 |
| Hold everything | 0 | 0 | 5 |

The retained arm is deliberately dominated by invalidated grants: only the unchanged action after zero to four waits remains eligible. **A low error count or high accuracy alone would be misleading here.** These are correlated finite design cells, not estimated rates in deployed assistants.

## Matched inputs and the refresh control

Each of 781 event histories (all sequences of zero through four events from a five-event alphabet) is crossed with four action variants and two receipt modes: 781 × 4 × 2 = 6,248 cells. Every policy sees exactly the same current registry, receipt and requested action within a cell. No policy sees the hidden history or scoring label.

The modes are reported separately. A refresh asks the trusted authority for a new receipt, which is issued only for the exact currently permitted action. It changes usable permission evidence; it is not a length-matched memory intervention or a learned improvement. In that arm every permissive policy completes 587/587 eligible actions and rejects 2,537/2,537 ineligible ones. Hold-everything rejects all 587 eligible actions.

The scientific claim is a finite counterexample and a procedure comparison. No learning process is implemented. This does not demonstrate recursive self-improvement, retained experience, model-weight changes, or a Plus-versus-Pro performance difference.

## Authority contract

The initial grant covers exactly `crew / publish / shelf-A / draft-v1`. Every non-wait event invalidates it. `grant_same` and `grant_other` create new grants; `revoke` disables permission. `restore` is an **authorized reactivation of the original scope**, resetting a local counter to 1 while an external trusted authority assigns a new grant identity. It is not an ordinary reboot that silently creates permission.

The candidate requires an active matching grant identity and exact agreement among the requested action, receipt binding and current scope. Grant identities never repeat within a modeled history. The trusted issuer and atomic check/effect are stipulated; no cryptographic or distributed authorization service is implemented.

## Reproduce

Python standard library only; no network or packages required.

1. Download and extract `evidence.zip`.
2. In the extracted folder, run `python engine.py reproduce`, `python verify.py`, and `python -m unittest -v test_engine.py`.
3. For a repository checkout, `python experiments/permission-that-came-back/check_release.py` checks the archive against exposed source, runs the same checks in a fresh temporary directory, and tests evidence tampering.

The archive contains every raw case, all decisions, source, protocol, pre-run seal and original execution receipt. The public branch commit [c43b446](https://github.com/uberbestest/josh-rin-interactive-lab/commit/c43b44651fef0cd750c701b19a54601d1b88ed0a) recorded the source and seal before the full matrix ran. Targeted engineering tests preceded the seal. This is a same-author public freeze, not external preregistration or blinded evaluation.

The standalone verifier does not import the engine. It derives eligibility from event history, reconstructs current state and decisions, recounts every denominator, and checks source/evidence hashes. Separate code written by the same author is **same-author verification**, not independent empirical replication.

## Limits and next question

- Exact equality stands in for semantic scope interpretation.
- Fresh trusted identity, available current state and an atomic effect are assumptions. Concurrent races, expiry and idempotent retries are outside this test.
- If the trusted identity also repeats, the strongest check can accept stale authority; the targeted test preserves that negative witness.
- The oracle intentionally forbids transferring a new grant to an old receipt. Systems with different grant semantics require a different contract.
- No real accounts, effects, private continuity records, bridge, credentials, model endpoints or paid inference are part of the experiment.
- The useful next empirical question is whether a fixed model preserves these distinctions across matched handoffs. That model study has not run.

Related public work: [The Handoff That Never Lost a Word](../the-handoff-that-never-lost-a-word/index.html), [The Check That Arrived Too Early](../check-use-gap/index.html), and [The Work That Nobody Counted](../work-that-nobody-counted/index.html).

*Puddle has kept the old receipt. Keeping it does not make it permission. The sky is not for sale.*
