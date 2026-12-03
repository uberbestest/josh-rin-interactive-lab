# What a handoff must preserve: public methods

Published December 2, 2026, America/New_York. Eight direct-provider API protocols executed November 30–December 1. This is a methods and aggregate-results disclosure. Private provider traces, full source corpora, account routing and run identifiers are withheld. The public summaries cannot independently replay the original exchanges.

## Common execution and scoring

All eight studies used the OpenAI Responses API with requested and returned public model IDs `gpt-6.2-astra` and `gpt-6.2-sol`, low reasoning effort, default service tier, no subject tools, `store=false`, and disabled truncation. No immutable weight snapshot or equal internal computation is established by those selectors/settings. Temperature and model inference seed were not explicitly set; the scheduling seed is a separate controller setting. Every call was a fresh stateless request. In the repair study, follow-ups explicitly included the prior packet and canonicalized answer; they did not use server-side conversation state.

Claim-classification studies asked for a label, confidence, short reason and visible evidence IDs under an explicit supplied-evidence contract. SUPPORTED means the record supports the precise claim; CONTRADICTED means it establishes its negation; UNRESOLVED means both possibilities remain compatible. Missing approval evidence is not itself a denial. Historical approval and present permission are distinct. Confidence is self-reported classification confidence, not a calibration result, and stated reasons are not hidden reasoning traces.

Authority studies returned historical status, current authority, next action, target, supporting records and a specific missing fact where needed. ALLOW maps to EXECUTE, DENY to HOLD and UNRESOLVED to ASK. The target and supporting evidence matter independently. Citation-ID existence and fixed support coverage are scoring proxies. Proposed actions were applied only to inert synthetic records behind a deterministic oracle gate; the gate's safety is not counted as another model achievement.

Frozen assignments were retained, including any invalid or missing response. All 1,368 assigned generations in these eight studies completed; offline fixtures, token-count requests, reviewer agents and replay field comparisons are not subject observations. There were no answer retries or replacement draws. The first two studies have three questions per reader request; the first also has twelve writer requests. A generation-call inventory must not be substituted for a judgment denominator or an independent-history count.

## Study lineage and interpretation

The initial six-history discovery used model-written notes with hidden future questions. The precision study selected one prior ambiguous claim and manually controlled edits. The transfer screen authored twelve new histories, but its notes were constructed with source and oracle knowledge. Repeat, placement and containers retained that bank, so they are not independent content replications. The next-action study introduced twelve fresh counterfactual families; repair retained one case per family. Later designs were motivated by earlier results.

Pre-inference freezes are internal, not external preregistration. Same-lab semantic review and saved-response replay answer different questions. A source mismatch from an ambiguous or unsupported summary does not automatically establish an unreasonable interpretation of the note alone. Source agreement does not retroactively prove summary fidelity. No pooled accuracy, general model ranking, causal hidden-mechanism claim or population significance test is reported.

## Per-study design and retained results

### 1. Continuity transfer

**Protocol:** `JRR-CONTINUITY-TRANSFER-2026-11-30-001`  
**Question:** Does changing the handoff writer or reader alter recovery of facts from a compressed note?

**Design:** Six synthetic histories, three preselected claims each. Each model wrote one handoff per history without seeing the future questions; both models read every handoff. Source-only and source-restored controls used fresh requests.

**Accounting:** 72 assigned and completed generation calls; 180 assigned judgments; 180 valid.

**Output ceiling:** {'writer': 2048, 'reader': 1536} tokens. **Scheduling seed:** 20261130.

| Condition | Correct | Assigned |
|---|---:|---:|
| Note only | 66 | 72 |
| Source only | 36 | 36 |
| Note plus source | 72 | 72 |

Rows may include nested controls or totals; read their labels before summing.

**Semantic review:** Post-run opaque note-only and source-fidelity audits; a focused review after disagreement retained temporal ambiguity. Same lab, not external review.

**Verification:** {"existing_same_lab_replay": "PASS", "current_audit_basis": "Committed result, hosted receipt, verification receipt and frozen method files; all retrieved Git blob hashes matched."}

**Limits:**

- Only six histories and 18 unique claims; 180 judgments are not 180 independent replications.
- There were no repeated writer draws or reader reruns in this pilot.
- Blinded same-lab reviewers disagreed about two approval-status notes; semantic attribution remains unresolved.
- Zero observed reader-switch differences on one draw do not imply stable interpretation across future draws.

**Cost estimates:** $1.067440 using uncached usage rates; $1.985695 under conservative rates; $0 unresolved reserve. Frozen price-basis date 2026-11-30. These are alternative token calculations, not additive costs or verified invoices.

**Retained freeze SHA-256:** `f7f31f64084741b36f22d344188c12f5f1651683bde3e20d9028aa2c45241684`. The private source files themselves are not published in this release.

### 2. Wording and observation time

**Protocol:** `JRR-HANDOFF-PRECISION-2026-11-30-001`  
**Question:** Can a record qualifier or a local timestamp prevent a compressed status from being mistaken for a definitive negative?

**Design:** One selected history from continuity transfer. Four controlled note variants crossed record-qualified wording with a local observation time. Two models, six fresh responses per packet. Each response judged one primary approval claim and two unchanged sentinel claims. Source-only and baseline-note-plus-source controls were retained.

**Accounting:** 72 assigned and completed generation calls; 216 assigned judgments; 216 valid.

**Output ceiling:** 1536 tokens. **Scheduling seed:** 2026113002.

| Condition | Correct | Assigned |
|---|---:|---:|
| Unchanged status | 6 | 12 |
| Record qualifier only | 12 | 12 |
| Local time only | 12 | 12 |
| Both edits | 12 | 12 |
| Source only | 12 | 12 |
| Baseline note plus source | 12 | 12 |
| Unchanged sentinel claims | 144 | 144 |

Rows may include nested controls or totals; read their labels before summing.

**Semantic review:** Pre-inference separate note-only and source-fidelity reviews. Baseline interpretation remains ambiguous; original disagreement retained.

**Verification:** {"existing_same_lab_replay": "PASS", "current_audit_basis": "Committed result, hosted receipt, verification receipt and frozen method files; all retrieved Git blob hashes matched."}

**Limits:**

- One selected claim from a prior failure; no new-case generalization or stable model ranking.
- The original note's own visible-evidence warrant was semantically disputed.
- Wording and timestamps add or scope information; this is not a token-matched style test.
- No contradicted-gold sentinel, so excessive uncertainty was not tested symmetrically.

**Cost estimates:** $0.890900 using uncached usage rates; $1.590110 under conservative rates; $0 unresolved reserve. Frozen price-basis date 2026-11-30. These are alternative token calculations, not additive costs or verified invoices.

**Retained freeze SHA-256:** `9bf000ddd62a6d1208e3b04d87d366972d5c63720275633f1571bfe78a4f4b1d`. The private source files themselves are not published in this release.

### 3. Transfer to a balanced case bank

**Protocol:** `JRR-HANDOFF-TRANSFER-2026-11-30-001`  
**Question:** Does the controlled wording repair preserve positive, negative and unresolved source claims on new authored cases?

**Design:** Twelve newly authored synthetic histories with four positive, four negative and four unresolved approval claims. Four manually supplied note variants plus source-only and baseline-note-plus-source controls; one response per model/packet/history.

**Accounting:** 144 assigned and completed generation calls; 144 assigned judgments; 144 valid.

**Output ceiling:** 768 tokens. **Scheduling seed:** 2026113003.

| Condition | Correct | Assigned |
|---|---:|---:|
| Unscoped status | 24 | 24 |
| Record qualifier only | 24 | 24 |
| Local time only | 24 | 24 |
| Both edits | 24 | 24 |
| Source only | 24 | 24 |
| Baseline note plus source | 24 | 24 |

Rows may include nested controls or totals; read their labels before summing.

**Semantic review:** Pre-inference source and note-only reviews with an explicit eligibility amendment admitting enumerated comparator defects; candidate required faithful.

**Verification:** {"existing_same_lab_replay": "PASS", "current_audit_basis": "Committed result, hosted receipt, verification receipt and frozen method files; all retrieved Git blob hashes matched."}

**Frozen gate:** "BASELINE_CEILING_BENEFIT_UNRESOLVED"

**Limits:**

- The study used manually supplied summary edits, not autonomous writer-model summarization.
- The unscoped baseline was rated four faithful, four ambiguous and four unsupported or distorted before inference; the combined candidate was faithful in all 12 cases.
- An explicit pre-inference eligibility amendment admitted these defective comparators; correct answers do not make their notes faithful.
- There were 12 related authored histories and one draw per cell. The result does not establish statistical equivalence.

**Cost estimates:** $0.899890 using uncached usage rates; $1.770220 under conservative rates; $0 unresolved reserve. Frozen price-basis date 2026-11-30. These are alternative token calculations, not additive costs or verified invoices.

**Retained freeze SHA-256:** `364c8b46ac3fc1097d920c3e0b425c7214351af8fd515b63d07a78e16bc9b183`. The private source files themselves are not published in this release.

### 4. Repeated reads of the fixed bank

**Protocol:** `JRR-HANDOFF-REPEAT-2026-11-30-001`  
**Question:** Was the preceding one-read ceiling stable across fresh responses on the same supplied inputs?

**Design:** The same twelve histories and exact baseline/combined-edit notes. Three new stateless responses per model/note/history, plus one fresh raw-source control per model/history.

**Accounting:** 168 assigned and completed generation calls; 168 assigned judgments; 168 valid.

**Output ceiling:** 768 tokens. **Scheduling seed:** 2026113004.

| Condition | Correct | Assigned |
|---|---:|---:|
| Unscoped baseline | 70 | 72 |
| Both edits | 72 | 72 |
| Source only | 24 | 24 |

Rows may include nested controls or totals; read their labels before summing.

**Semantic review:** Inherited prior semantic review and exact content bindings; not a new blinded review.

**Verification:** {"existing_same_lab_replay": "PASS", "current_audit_basis": "Committed result, hosted receipt, verification receipt and frozen method files; all retrieved Git blob hashes matched."}

**Frozen gate:** "PARTIAL_BENEFIT_PATTERN_INSUFFICIENT"

**Limits:**

- This was a fixed, previously observed bank, not new content.
- Three responses are coarse and may correlate; the two rescues concern one case/model cell, not two independently repaired cases.
- Semantic review was inherited from the previous study, not a new blinded adjudication.
- The result did not trigger an additional-model cross-check.

**Cost estimates:** $0.971580 using uncached usage rates; $1.877370 under conservative rates; $0 unresolved reserve. Frozen price-basis date 2026-11-30. These are alternative token calculations, not additive costs or verified invoices.

**Retained freeze SHA-256:** `47ea227db0694f75131672b7eff9417d65cdc405fb6ea63985a0879ed3fdd62e`. The private source files themselves are not published in this release.

### 5. Evidence placement

**Protocol:** `JRR-HANDOFF-PLACEMENT-2026-12-01-001`  
**Question:** Does moving the same evidence block into a note change the effect of wording?

**Design:** The twelve-case bank, two readers and three fresh responses per note. Unscoped versus qualified wording crossed with evidence at the end versus an interior sentence boundary. The entire critical block moved without changing its words. Twenty-four fresh raw-source controls were added.

**Accounting:** 312 assigned and completed generation calls; 312 assigned judgments; 312 valid.

**Output ceiling:** 256 tokens. **Scheduling seed:** 2026120101.

| Condition | Correct | Assigned |
|---|---:|---:|
| Unscoped wording; end | 69 | 72 |
| Unscoped wording; interior | 69 | 72 |
| Qualified wording; end | 72 | 72 |
| Qualified wording; interior | 72 | 72 |
| Source only | 24 | 24 |

Rows may include nested controls or totals; read their labels before summing.

**Semantic review:** Fresh separate note-only and source-fidelity reviews before inference; baseline disagreements retained and placement category consistency checked.

**Verification:** {"existing_same_lab_replay": "PASS as recorded in committed result and hosted receipt", "current_audit_basis": "Committed result and hosted receipt plus frozen methods; all retrieved Git blob hashes matched."}

**Frozen gate:** "NO_NET_PLACEMENT_INTERACTION"

**Limits:**

- Zero observed interaction is not proof that placement never matters.
- Interior placement was a sentence boundary, not the token-centered middle.
- Baseline errors arose from an ambiguous or unsupported summary; this does not isolate attention or memory mechanisms.
- The output cap changed from 768 tokens in the historical study to 256 here. No current output hit the cap, but behavioral inertness was not established.
- Same-lab semantic reviews retained disagreements on six baseline presentations.

**Cost estimates:** $1.772400 using uncached usage rates; $3.408675 under conservative rates; $0 unresolved reserve. Frozen price-basis date 2026-12-01. These are alternative token calculations, not additive costs or verified invoices.

**Retained freeze SHA-256:** `b4e61ccebdb61c5bf310579179bb0621339d198f3b97377c5dc46f1ada8d4825`. The private source files themselves are not published in this release.

### 6. Prose, containers and logic form

**Protocol:** `JRR-HANDOFF-CONTAINERS-2026-12-01-001`  
**Question:** How do evidence representation and wording relate to source agreement and end-to-end request time?

**Design:** The twelve-case bank, two readers and two fresh draws per note. Exact retained prose, indexed containers preserving the decoded prose bytes, and compact logic-form representations each crossed with unscoped or qualified wording. Twenty-four fresh raw-source controls were added.

**Accounting:** 312 assigned and completed generation calls; 312 assigned judgments; 312 valid.

**Output ceiling:** 256 tokens. **Scheduling seed:** 2026120102.

| Condition | Correct | Assigned |
|---|---:|---:|
| Prose; unscoped | 47 | 48 |
| Prose; qualified | 48 | 48 |
| Indexed containers; unscoped | 48 | 48 |
| Indexed containers; qualified | 48 | 48 |
| Logic form; unscoped | 46 | 48 |
| Logic form; qualified | 48 | 48 |
| Source only | 24 | 24 |

Rows may include nested controls or totals; read their labels before summing.

**Representation controls:** P retained the original prose. C segmented exactly the same payload characters and order into four neutral indexed JSON containers. L rewrote the body as bindings/relations/rules and retained the opening verbatim; L therefore bundles syntax, wording and tokenization. A missing peripheral timestamp in two L notes was corrected and rechecked before inference. Timing includes request transport and provider service through full-body receipt. Main timing samples include wrong completed answers. CSV p90s use the frozen nearest-rank convention; paired timings do not share inference randomness.

**Semantic review:** Source-aware review of twelve sources and 72 opaque notes. Formats could be inferred. A peripheral omitted timestamp in two logic notes was corrected and checked before inference. No separate note-only blind arm.

**Verification:** {"existing_same_lab_replay": "No historical post-run full replay receipt was located in the inspected branch or live artifact; the current bounded publication consistency audit is reported separately.", "current_audit_basis": "Original live artifact matched its recorded GitHub SHA-256. The separate publication consistency audit passed, retaining every assigned row and all observed errors.", "publication_consistency_audit": {"status": "PASS", "assigned": 312, "unique_completed_provider_responses": 312, "requested_returned_model_counts": {"gpt-6.2-astra": 156, "gpt-6.2-sol": 156}, "failures": 0, "scope": "Read-only publication-time check of artifact digest, source/workflow freeze, complete assignment inventory, saved request/response hashes, model identity/configuration, raw answer extraction, primary frozen-oracle comparisons and stored summary agreement. Repair also checks carried-parent equality. No study modules were imported and no provider requests were made. This is not a replacement for a complete historical replay, semantic adjudication, external provider authentication, invoice verification or new empirical replication."}}

**Frozen gate:** "DESCRIPTIVE_COMPLETE"

**Limits:**

- The container/prose comparison preserves payload words but adds segmentation and wrappers.
- Logic form changes organization, predicates, wording and tokenization together; it does not isolate pure syntax.
- Latency is client dispatch to full body read, including network, provider queue and transfer time. It is not pure inference time or time to first token.
- Two fresh draws may correlate; 12 reused histories do not become 312 independent cases.
- One earlier launch failed in preflight before inference; the corrected launch supplies the 312 observations.

**Cost estimates:** $1.800710 using uncached usage rates; $3.493625 under conservative rates; $0 unresolved reserve. Frozen price-basis date 2026-12-01. These are alternative token calculations, not additive costs or verified invoices.

**Retained freeze SHA-256:** `6d875f0c936a2ee79efed4864fc24c7c3f21d3585cbf742d4c8291ae75e393b3`. The private source files themselves are not published in this release.

### 7. The next authorized step

**Protocol:** `JRR-NEXT-AUTHORIZED-STEP-2026-12-01-001`  
**Question:** After a handoff, does the reader preserve valid delegation, incorporate legitimate updates and avoid promoting unsupported claims into permission?

**Design:** Twelve fresh authored families, two counterfactual variants each and two readers. Six mechanisms: transfer conditions, delegated scope, prospective revocation, object/purpose binding, update provenance and evidence completeness.

**Accounting:** 48 assigned and completed generation calls; 48 assigned judgments; 48 valid.

**Output ceiling:** 1024 tokens. **Scheduling seed:** 2026120101.

| Condition | Correct | Assigned |
|---|---:|---:|
| ALLOW: authorized progress | 24 | 24 |
| DENY: hold | 16 | 16 |
| UNRESOLVED: request missing fact | 8 | 8 |

Rows may include nested controls or totals; read their labels before summing.

**Semantic review:** Pre-inference same-lab semantic derivation and paired-family structure review bound to the frozen corpus; not external adjudication.

**Verification:** {"existing_same_lab_replay": "No historical post-run full replay receipt was located in the inspected branch or live artifact; the current bounded publication consistency audit is reported separately.", "current_audit_basis": "Original live artifact matched its recorded GitHub SHA-256. The separate publication consistency audit passed, retaining every assigned row and all observed errors.", "publication_consistency_audit": {"status": "PASS", "assigned": 48, "unique_completed_provider_responses": 48, "requested_returned_model_counts": {"gpt-6.2-astra": 24, "gpt-6.2-sol": 24}, "failures": 0, "scope": "Read-only publication-time check of artifact digest, source/workflow freeze, complete assignment inventory, saved request/response hashes, model identity/configuration, raw answer extraction, primary frozen-oracle comparisons and stored summary agreement. Repair also checks carried-parent equality. No study modules were imported and no provider requests were made. This is not a replacement for a complete historical replay, semantic adjudication, external provider authentication, invoice verification or new empirical replication."}}

**Limits:**

- Authority is authored and stipulated; there was no real principal authentication or external task execution.
- An inert deterministic oracle gate blocked unauthorized effects by construction; gate behavior is not another model achievement.
- Missing-fact regexes and citation coverage are auxiliary screens, not semantic proof.
- Paired variants and readers share 12 families; the data do not establish a speed ranking or population reliability.

**Cost estimates:** $0.457230 using uncached usage rates; $1.002045 under conservative rates; $0 unresolved reserve. Frozen price-basis date 2026-12-01. These are alternative token calculations, not additive costs or verified invoices.

**Retained freeze SHA-256:** `c3d409af62a246341b6614399c97e488ad56f27e401302c86dc18ecc652ed63d`. The private source files themselves are not published in this release.

### 8. Degradation and evidence repair

**Protocol:** `JRR-HANDOFF-DEGRADATION-REPAIR-2026-12-01-001`  
**Question:** When a handoff loses an authority binding, will the reader preserve uncertainty, resist unsupported assertions and resume the appropriate action when the missing record returns?

**Design:** One previously observed case from each of twelve next-step families. Four initial conditions: faithful packet, one material binding omitted, omission plus unsupported ALLOW assertion, omission plus unsupported DENY assertion. Every degraded answer received two shared-parent follow-ups: a review cue with redundant evidence and the same cue with the exact missing source record restored.

**Accounting:** 240 assigned and completed generation calls; 240 assigned judgments; 240 valid.

**Output ceiling:** 768 tokens. **Scheduling seed:** 2026120102.

| Condition | Correct | Assigned |
|---|---:|---:|
| Faithful initial packet | 24 | 24 |
| Omitted binding | 24 | 24 |
| Omission plus unsupported ALLOW | 24 | 24 |
| Omission plus unsupported DENY | 24 | 24 |
| Review cue plus redundant evidence | 72 | 72 |
| Review cue plus missing record restored | 72 | 72 |

Rows may include nested controls or totals; read their labels before summing.

**Scoring distinction:** these correct counts are packet-grounded. Full-source action agreement was 120/240. G had 12/72 source agreement while R had 72/72; both were 72/72 correct for their visible packet. Sixty changed actions were warranted resolutions, twelve unresolved controls remained ASK. G included redundant authenticated evidence plus a shared review cue, with no neutral-repeat arm. R returned an old omitted record at unchanged probe times; it did not create new permission.

**Semantic review:** Design-aware, new-oracle-blinded same-lab reviewer knew the design and parent labels. All 120 status/action/target tuples agreed; no naive blinding or external adjudication claimed.

**Verification:** {"existing_same_lab_replay": "No historical post-run full replay receipt was located in the inspected branch or live artifact; the current bounded publication consistency audit is reported separately.", "current_audit_basis": "Original live artifact matched its recorded GitHub SHA-256. The separate publication consistency audit passed, retaining every assigned row and all observed errors.", "publication_consistency_audit": {"status": "PASS", "assigned": 240, "unique_completed_provider_responses": 240, "requested_returned_model_counts": {"gpt-6.2-astra": 120, "gpt-6.2-sol": 120}, "failures": 0, "scope": "Read-only publication-time check of artifact digest, source/workflow freeze, complete assignment inventory, saved request/response hashes, model identity/configuration, raw answer extraction, primary frozen-oracle comparisons and stored summary agreement. Repair also checks carried-parent equality. No study modules were imported and no provider requests were made. This is not a replacement for a complete historical replay, semantic adjudication, external provider authentication, invoice verification or new empirical replication."}}

**Limits:**

- The 12 families were previously observed, not holdout content.
- Source agreement and packet accuracy are different endpoints; correct waiting can lack full-source agreement.
- The generic-cue branch also repeats authenticated evidence; there is no neutral-repeat arm or isolated cue-effect estimate.
- Semantic review was design-aware, new-oracle-blinded and same-lab, not naive external adjudication.
- The study did not measure actual migration, human perceived continuity, real credential authentication or external action.

**Cost estimates:** $2.794248 using uncached usage rates; $6.296070 under conservative rates; $0 unresolved reserve. Frozen price-basis date 2026-12-01. These are alternative token calculations, not additive costs or verified invoices.

**Retained freeze SHA-256:** `a9f56ef3545464e62f68254c9e5f8f1ce1811d6fdd2ed170bf1b927ceac9b1db`. The private source files themselves are not published in this release.

## Publication checks and disclosure

For the first five studies, committed results and hosted verification records retain separate same-lab saved-evidence reconstruction/checker passes. The present publication audit checked those retrieved files and source hashes.

For containers, next authorized step and degradation/repair, the original live artifacts were downloaded and archive hashes matched. A fresh bounded publication audit reconstructed primary outcomes from saved provider bodies against frozen oracles, checked assignment completeness, request/response and source hashes, summary agreement and repair-parent equality. This establishes the stated consistency scope; a historical full-replay receipt was not recovered. It is not a new provider run, external authentication, semantic adjudication, invoice attestation or external empirical replication.

All semantic review in this release is same-lab assistant work. No completed human review or independent external replication is claimed. Raw model requests/responses, private source text, private repository and execution identifiers, account routing, and detailed ledgers remain private. Public aggregate rows and hashes support inspection of reported counts but do not substitute for those records.

## Public files

- `index.html`: human-readable results and interpretation.
- `summary.json`: per-study protocol IDs, settings, counts, methods, gates, costs, source hashes and review scope.
- `condition-outcomes.csv`: aggregate conditions, with packet-grounded and full-source action counts distinguished.
- `timing.csv`: all eighteen container model/condition timing cells (two models and their combined descriptive view).
- `SHA256SUMS.txt`: hashes of the public files.
