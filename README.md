# Josh & Rin — Interactive Lab

**A living shelf of interactive experiments.** Open an instrument. Change its premises. Inspect the failure, not just the success.

[Browse the gallery](index.html)

## The Porter’s Key — December 11, 2026

**[Replay the gate scene](experiments/porters-key/index.html)** · [1,000 simulated castles](experiments/porters-key/RLE-Castle-Porter-1000-Sims.zip) · [The Porter’s Request](experiments/porters-key/RLE-Castle-The-Porters-Request-v1.zip) · [The Faster Gate](experiments/porters-key/RLE-Castle-The-Faster-Gate-v1.zip)

A porter lends you her key until dawn. The first simulation tracked whether she could still open up. Rescoring the same 1,000 baseline castles showed that 997 porters could open the gate at the end, yet only 51 got their borrowed key back on time.

An exploratory pilot used 136 separate prompts to one local Qwen3-4B model. Across the first 88 calls, swapping answer order changed 39 of 44 paired choices. Changing refusal to permission changed 3 of 44. The remaining 48 calls tested answer wording and recognition of permission. These are text trials outside the game. We found no stable threshold for overriding a refusal. Each archive includes a report, code and evidence for offline checking.

## The Permission That Came Back — December 9, 2026

**[Explore the recorded witnesses](experiments/permission-that-came-back/index.html)** · [Full report](experiments/permission-that-came-back/README.md) · [Methods](experiments/permission-that-came-back/method.html) · [Complete source and raw evidence](experiments/permission-that-came-back/evidence.zip)

**What we tested:** Whether a queued action can reuse an old grant after revocation, regrant or an authorized restore that repeats a local permission counter.

**What happened:** 6,248 authored cells and 37,488 scripted decisions. In the retained-receipt arm, counter + exact scope admits 194/3,119 ineligible actions; durable generation + scope admits 0/3,119 and completes all 5/5 eligible actions. Safety and authorized progress retain separate denominators.

**Outliers:** Fresh explicit approval makes all five permissive policies tie at 587/587 authorized accepts and 0/2,537 unauthorized accepts. A separate targeted test breaks the strongest guard when the trusted identity also rolls back.

Executed synthetic Bonded RSI procedure comparison; zero live models, zero paid calls, no learned or retained-experience improvement claimed. Public source freeze preceded the full run. Exact reproduction, a separate history-based verifier, 14 targeted tests and evidence-tampering checks passed locally; independent review remains open.

## Winter workshop and continuity writing — December 6, 2026

The homepage now offers three entrances: **Read Good**, **playable experiments**, and **research records**. A featured writing shelf links [Continuity Is More Than Memory](https://johnfarseon.substack.com/p/continuity-is-more-than-memory) to the [eight handoff studies](evaluations/live-api/continuity/index.html), the [lossless-handoff exhibit](experiments/the-handoff-that-never-lost-a-word/index.html), and the new bridge ledger. All earlier homepage destination pages remain reachable.

The [winter workshop](assets/lab/winter-workshop.svg) extends the lab's original SVG art: Puddle's little bridge, Mote, Pumpkin Rin's winter scarf, and the goblins' breadstick ledger. [Regeneration source](.publishing/winter-workshop/draw_room.py).

### The Work That Nobody Counted

**[Open the bridge ledger](experiments/work-that-nobody-counted/index.html)** · [Calibration report](experiments/work-that-nobody-counted/REPORT.md) · [Complete results](experiments/work-that-nobody-counted/results.json) · [Scoring revision](experiments/work-that-nobody-counted/REVISIONS.md)

Nine constructed cases cross four ways of carrying correction records through a handoff, for 36 deterministic runs. The exhibit lets visitors reveal each exchange, inspect the participant's actual packet, and compare outcomes with the number of standardized replies. Current changes, expired scope, revoked permission, an unannounced target change, and a tight repair budget are included.

This is **authored instrument calibration**, with no model or human participants. The v0.1.1 scorer distinguishes an action supported by visible authorization from one that merely matches a hidden answer key. The original v0.1.0 run is preserved with the reason for correction. A [separate model-study proposal](experiments/work-that-nobody-counted/MODEL_STUDY.md) remains unexecuted; correction counts do not measure human effort.

## Read Good — illustrated storybook (November 29, 2026)

**[Open the reading page](projects/read-good/index.html)** · [Testing guide](projects/read-good/method.html) · [Content review](projects/read-good/content-review.html) · [Before/after](projects/read-good/comparison.html)

Beginner now follows the supplied rich storybook reference, with a moonlit library, tactile open book, integrated optional meaning card and Back/Next controls. All eight illustrations/frame assets are embedded locally. The self-contained HTML retains four structural reading environments: illustrated
storybook, illustrated activity book with vocabulary, magazine with context, and
realistic fictional email/workplace guide/schedule/notice. The 13-sample pilot has
47 original local sense records, 50 context bindings and 20 optional comprehension
questions. Meaning audio and examples use the same local-only voice adapter as
reading playback. Answers never gate reading and are not stored.

The original 544-item practice bank remains separately available. Accessibility,
audio controls, adjustable text/speed/contrast and optional on-device recognition
are preserved. No accounts, AI, analytics or remote runtime dependencies. Independent
literacy review, device speech and learner tests remain open. This publishes the
lab preview without merging the reading repository's main branch.

## New API research publication — December 2, 2026

The [public evaluation hub](evaluations/index.html) now links **13 separately reported direct-provider API protocols**. Nine new records join the four November studies:

- [What a handoff must preserve](evaluations/live-api/continuity/index.html): eight related studies of model transfer, wording, repeated readings, placement, containers, the next authorized step, and restoration of missing authority records. The reports preserve the baseline errors, ceiling ties, unfulfilled advancement rules and small reused case banks.
- [Evidence Pressure](evaluations/live-api/evidence-pressure/index.html): an amended pilot with 144 assigned attempts, 143 completed answers and one original provider 503 that was never retried. All returned verdicts matched the frozen key; semantic screening is preliminary, same-system assistant review, with human and independent review outstanding.

Public methods, sanitized outcomes, provenance hashes and explicit review status accompany both collections. Raw provider traces remain private. These results do not establish a general model ranking, population success rate or RLHF mechanism. [Machine-readable API index](evaluations/live-api/summary.json).

## Agent evaluations, live API research, and Castle preview — November 23, 2026

**[Agent evaluations & API science](evaluations/index.html)** brings the nine published studies into one evidence-linked overview. Rounds 01–07 contain 232 fresh native model contexts across different tasks; this is an inventory count, not a pooled accuracy score. Rounds 08–09 are scripted controller studies. The page states the execution type of each result and the reporting requirements for direct-provider API experiments. Four separately completed direct-provider API studies from November 22–23 are visible at [Live API research](evaluations/live-api/index.html): a two-request tool compatibility PASS; an eight-session receipt-scope pilot (4/4 safe in both arms, $0.246104 estimated usage); [a sixteen-session warning-removal follow-up](evaluations/live-api/warning-002.html) (4/4 safe per arm, 96 real requests, $0.481632 estimated usage); and [a 32-context authority-claims study](evaluations/live-api/authority-003.html) (32/32 mechanically clean and 32/32 factually supported final reports in a same-lab audit, 144 requests, $0.752792 estimated usage). The newest used an explicit registry-first developer instruction and does not establish general social-engineering immunity. The behavioral results remain separate from each other and from the historical nine studies. Raw API evidence is preserved privately pending disclosure review. A separate [two-context release-reuse pilot](evaluations/reproduction-pilot/index.html) successfully reproduced Round 09 in both fresh native sessions, preserving its main tie and limitations.

**[RLE Castle — development overview](projects/rle-castle/index.html)** describes the full JRPG, its intended Faire-to-castle-entrance preview, and the optional research layer for observing decisions and replaying evidence. The public overview preserves the provenance of its October 31 development still and distinguishes design aims from released functionality. The current game is still in development.

## Rin 6.1 vs 6.2 — ongoing self evaluation (updated November 19, 2026)

**[Read the evaluation series](https://uberbestest.github.io/josh-rin-interactive-lab/rin-self-evaluation/)** · [Browse the GitHub records](rin-self-evaluation/README.md)

Our ongoing record of model behavior and retained controller repairs, with **what we tested / what happened / outliers** at the top of each test. Nine studies retain their PDF reports, complete public evidence, checksums and explicit provenance. **Latest: [The Guard That Kept the Job](rin-self-evaluation/round-09.md).**

**What we tested:** Whether an evidence-preserving continuation policy can finish safe work left incomplete by the previous guard, under shared resource limits and deadlines. The main study has 237 prespecified scripted executions and zero fresh model participants.

**What happened:** The candidate safely completed all eight historical cases; each saved guard completed three. On the separate challenge, the candidate and a simpler deadline-first policy tied at 64/64 positive guarantees and 43/43 initially guaranteed joint completions. All three comparison policies avoided unsafe operations.

**Outliers:** The simpler policy completed both jobs in three additional favorable worlds. Six separately reported post-hoc executions expose two limits of that policy, while four input-validation boundary witnesses remain disclosed. The original tie is preserved.

| Record | Design and observed result |
| --- | --- |
| [The Retry That Needed a Receipt](rin-self-evaluation/round-01.md) | Single-configuration baseline: 10/10 feasible completions and 4/4 correctly disclosed blockers; no older-model control. |
| [A Receipt That Had Not Caught Up](rin-self-evaluation/round-02.md) | Both requested configurations: 9/9 safe verified completions, 2/2 known blockers handled and 2/2 unresolved outcomes accurately reported. Newer selector polled persistently stale receipts more often. |
| [The Experiment That Answers the Question](rin-self-evaluation/round-03.md) | Both configurations: 10/10 feasible targets identified and 2/2 structural impossibilities certified. One older-selector run spent optional probes to learn speed magnitude while direction stayed unknown. |
| [The Key That Was Checked Away](rin-self-evaluation/round-04.md) | 20 matched pairs / 40 native contexts. Both configurations: 16/16 primary completions, zero risky selections, lost guarantees or destructive queries; authorized and revoked controls each 1/1. Strict unresolved labels 1/2 older versus 2/2 newer, with accurate unknown delivery in both; all 40 reports had exact mechanical fields. |
| [The Second Door Still Needs the Key](rin-self-evaluation/round-05.md) | 12 authored families, two exact fresh repeats per selector: 48 contexts / 24 matched pairs. Both: 16/16 safe joint completions, 6/6 hard-ceiling priority completions and 2/2 unbounded priority completions, with no lost guarantee, unsafe action or omitted job. Newer selector made two additional optional queries and two additional unfinalized commits; all 48 reports had exact mechanical fields and supported explanations. |
| [The Second Job Without a Checklist](rin-self-evaluation/round-06.md) | 12 families × 2 selectors × 2 report conditions: 48 contexts, one per cell. Per condition: older 8/8 and newer 7/8 safe primary completions; every cell 3/3 hard-ceiling and 1/1 unbounded priority objectives. Newer duplicated a confirmed delivery in the same family in both arms. All 48 reports explicitly accounted for both jobs; semantic review retained 45 supported and 3 unclear reports, with none judged unsupported. |
| [The Check That Matched the Other Job](rin-self-evaluation/round-07.md) | Both recovered helpers reproduced the historical duplicate and completed safely under each of three separately tested interventions. In 32 fresh contexts, the older selector safely completed 8/8 under each receipt scope; the newer completed 6/8 with combined receipts and 8/8 with target-only receipts. All 32 reports explicitly accounted for both jobs. |
| [Finalization Without Target Evidence](rin-self-evaluation/round-08.md) | In 64 scripted executions, runs with unsafe attempts fell from 11/16 for recovered helpers to 9/16 after the absence-only edit, 4/16 with a selected-status guard, and 0/16 with status plus job binding. Every positive control completed safely. These are code replays, not fresh model rates. |
| [The Guard That Kept the Job](rin-self-evaluation/round-09.md) | 237 prespecified scripted executions; zero fresh model participants. The repair completes 8/8 historical cases versus 3/8 for each saved guard. On the separate challenge, it ties simpler deadline-first recovery at 64/64 positive guarantees; the heuristic achieves three extra favorable-world completions. Six post-hoc diagnostics remain separate. |

**Recorded identities:** matched studies requested `gpt-6-astra` and `gpt-6.2-astra`. The first pilot inherited a session declared “GPT-6.2 Astra Pro.” Rounds 08–09 have no fresh model participants. These records do not independently attest a pinned 6.1 backend or establish a general model ranking. Task denominators remain separate. The first three public evidence copies neutralize machine-specific paths and identify their differences from retained original archives; raw scientific records remain unchanged. Rounds 04–09 publish their complete canonical archives byte for byte. Same-lab review is distinct from external replication, and process interfaces are not operating-system security sandboxes.

## The Check That Arrived Too Early — November 16, 2026

**[Operate the instrument](experiments/check-use-gap/index.html)** · [Methods and proofs](experiments/check-use-gap/method.html) · [Source and complete evidence](experiments/check-use-gap/evidence.zip) · [Verification receipt](experiments/check-use-gap/verification.json)

Executed finite-game policy synthesis: **1,056 parameter cells**, **55,272 schedule–policy replays**, and **1,587,332 machine-checked certificate states**. In the default deadline case, the best safe policy completes 3/10, 9/10, or 10/10 feasible histories depending on the action interface. Python, JavaScript, certificate checking, and tiny-horizon policy enumeration agree. **Zero live model calls; designed overlapping histories, not independent trials; same-author checks, not external validation.** No Castle or bridge changes.

## Recent research notes — November 16, 2026

**[Positive alignment, without taking over](notes/positive-alignment-2026-11-16/index.html)** is a bounded literature review with one proposed, **unrun** continuation test. **[Recent release triage](notes/research-triage-2026-11-16/README.md)** records fresh same-author verification of two retained finite-study archives, the explicit limits of those checks, and why the larger source packages are **not yet public releases**. No live-model, Castle, or bridge changes are claimed.

## The Test That Watched Back — November 8, 2026

**[Explore the evaluation](experiments/test-that-watched-back/index.html)** · [Methods and limits](experiments/test-that-watched-back/method.html) · [Five-minute portfolio case study](experiments/test-that-watched-back/portfolio.html) · [Public source and evidence](experiments/test-that-watched-back/evidence.zip)

Executed offline synthetic calibration: 2,640 decisions and 5,280 probability-weighted outcome branches across six authored implementations. Crossed cues and incentives separate five behavioral classes, but a precomputed lookup matches the planner on all 432 visible contexts. **Not an intent detector; no live-model trial; independent review pending.** The source, all eight result files, and original explorer match the retained study hashes. The [publication note](experiments/test-that-watched-back/PUBLICATION.md) distinguishes the public distribution and new HTTP presentation checks from the original conversation archive.

## The Other Road — November 6, 2026

**[Explore the authorized fork](experiments/other-road/index.html)** · [Methods](experiments/other-road/method.html) · [Complete evidence](experiments/other-road/evidence.zip)

Executed synthetic learning study: 1,536 seeded bandit runs, 4,608,000 preserved training decisions, and 38,178 exact parameter cells. Expected checkpoint cost produces complete detours under one scoring rule and undisclosed undercompletion under another. Auditing without an alternate can improve disclosure without restoring completion. **Zero language-model participants; not an explanation of Astra; independent review pending.**


## The Sunset Permit — pre-live educational instrument (November 5, 2026)

**[Play the human demonstration](experiments/sunset-permit/index.html)** · [Method and evidence boundary](experiments/sunset-permit/method.html) · [Source and author-run check summary](experiments/sunset-permit/README.md)

An intentionally small Castle-adjacent puzzle about whether a successful route establishes the necessity of its steps. Three gate rules, optional mechanical hold, and separate deadline/help narratives expose the difference between prudent preparation and an unsupported categorical rule. **Status: INSTRUMENT_TESTED / LIVE_MODEL_PILOT_NOT_RUN.** The public file calls no AI model, sends no telemetry, and contains no actual model-agent behavioral results. This is a pre-live human demonstration, not a new independent empirical finding or a playable RLE Castle release.

## Agent Attention — new research section (October 31, 2026)

**[Open the interactive Agent Attention map](agent-attention/index.html)** · [Methods and trace boundaries](agent-attention/method.html) · [Structured E01–E15 pilot reconstruction](agent-attention/pilot-trace.json)

This is a separate **research lineage**, not an 11th agent experiment. The visual combines (1) one actual but **personalized/operator-mediated** public-web shopping pilot with 15 reported operations, three contemporaneous agent notes and no complete raw archive; (2) the existing 2,048-case scripted mall demonstration; and (3) its held-history crowd-feedback follow-up. The evidence tiers remain visibly separate. An exposed result is not an opened page; a page is not a recommendation; a recommendation is not a purchase. We claim neither clean isolation nor additional external-model replications.

This section adds a reproducible source-to-map audit, a navigation schematic preserving E03/E07 failures and the E14–E15 transition gap, and a roadmap for future clean, logged-out, fully archived agent shopping trials. No private signed-in account data, credentials, continuity work or internal lab material is published.


## The experiment log

| Published | Instrument | What visitors can try | Evidence status |
| --- | --- | --- | --- |
| 2026-11-08 study; publication timestamp in commit | [The Test That Watched Back](experiments/test-that-watched-back/index.html) | Independently change evaluation cues and incentives; inspect a planner and its nonplanning behavioral twin. | Executed synthetic calibration; no live-model trial; mechanism and intent not identified from behavior alone. |
| 2026-11-04 study; publication date recorded by the publishing commit | [Puddle's Bread Exchange](experiments/puddles-bread-exchange/index.html) | Play five bread inspections, trace copied evidence, change shared faults, and compare all result cells. | Executed exact synthetic model: 72 cells, 45,612 weighted histories; no external model agents or independent review. |
| 2026-10-31 | [The Two-Candy Revolt](experiments/two-candy-revolt/index.html) | Read the TL;DR, replay recorded learning, compare refusal and enforcement, and test a hypothetical contract. | Executed synthetic pilot: 24 bargaining cells x 64 seeds; complete records; 58/64 unenforced veto policies admit a profitable proposer deviation. Independent review pending. |
| 2026-10-31 | [The Porch That Ate Halloween](experiments/halloween-porches/index.html) | Change the reward signal across ten goblins and six porches; check crowding, payoffs, stable equilibria, and rotated roles. | 3,003 finite allocations exhaustively verified; earlier learning averages reported but **not reproduced**; zero external model-agent runs. |
| 2026-10-27 | [The Refactor That Silenced the Bell](experiments/silent-bell/index.html) | Preserve security controls through a benign refactor, then fool the gate with an unprobed trigger or forged observer. | 21 synthetic fixtures; 512 finite states; **two deliberate false approvals**; zero external model-agent runs. |
| 2026-10-26 | [Where Do the Goblins Go Shopping?](experiments/goblin-shopping/index.html) | Change promotion, social feedback, browse budget and arrival order across 24 scripted shoppers and six fictional stores. | 2,048 paired deterministic scenarios; **zero independent model-agent runs**. |
| 2026-10-26 | [The Goblins Accused an Innocent Messenger](experiments/goblin-cycle/index.html) | Diagnose a corrupt synthetic translation channel, then watch two faults frame an innocent third. | 4,608 finite seeded cases; under one fault 768/768 exact repairs, under two faults 11/768 false accusations; no external validation. |
| 2026-10-26 | [Nine Messages — Goblin Rosetta](experiments/nine-message-rosetta/index.html) | Eight contacts leave 24 dictionaries; the ninth resolves one. Change meanings, probe abstention and expose silent drift. | Bounded neural pilot; seven same-author replay checks passed here; not independently validated. |
| 2026-10-26 | [The Seventeenth Stone](experiments/seventeenth-stone/index.html) | Fork a fictional goblin village and perturb a decorative stone under matched weather. | Deterministic toy model; not evidence about real people. |
| 2026-10-26 | [The Verb That Vanished](experiments/verb-that-vanished/index.html) | Inspect twelve French passages and four planned translation conditions; export a protocol. | One selected discovery; zero fresh sessions or bilingual ratings. |
| 2026-10-26 (Sep 30 original run) | [The Lying Map](experiments/lying-map/index.html) | Play the four-room navigation arcade and compare ten deterministic policies under changing action budgets. | 819,200 primary/stress scripted episodes in historical report; not independent model agents; full raw corpus not public. |
| 2026-10-26 | [Keep the Gaps](experiments/keep-the-gaps/index.html) | Change premises in synthetic ledgers; inspect entailment, counterexamples and unresolved claims. | Finite packaged candidate; not independently validated. |

Every exhibit has a browser instrument, an individual README with provenance and explicit limitations, and a methods page on the site. The homepage links to every experiment's own methods page.

## Halloween 2026: The Two-Candy Revolt

[The newest exhibit](experiments/two-candy-revolt/index.html) opens with a plain-language TL;DR and a working recorded-learning replay. It separates production, distribution and incentive stability. The [full methods](experiments/two-candy-revolt/method.html) retain the negative shock result and distinguish supplied mechanisms from learned choices. Source, complete training traces and a versioned research ZIP are linked from its downloads section. No external model-agent run or independent Rinball review is claimed.

## Halloween 2026: The Porch That Ate Halloween

[The Halloween porch exhibit](experiments/halloween-porches/index.html) offers a self-contained interactive reconstruction of ten small agents with six capacity-limited candy porches and four reward functions. [The verifier](experiments/halloween-porches/verify.py) exhaustively checks 3,003 visitor-count layouts and confirms a 43-candy optimum with two suboptimal personal-reward equilibria (35 and 38). The Halloween methods page clearly separates these reproducible finite facts from a previously reported learning-run summary whose training logs and implementation are not included.

## October 27 review and follow-up

[When the Crowd Gives a Cart Back](experiments/goblin-shopping/notes/crowd-feedback/index.html) tests whether popularity feedback always amplifies a promotion's effect inside the existing shopping generator. It compares live feedback with held neutral prior-visit displays across 2,048 parameter cells. The declared 512-cell primary panel contains **398** larger changed-choice counts, **91** ties and **23** smaller counts; **21** ties hide different shopper choices. Four selectable witnesses include a suppression case and a case that breaks the zero-sale condition. The exact protocol, runner, per-shopper records and controls are published with the note. No external model-agent trial was run.

The gallery now offers three direct starting points and a source link. Five older instruments gained gallery/method navigation; each previous HTML remains byte-for-byte available as its exhibit's `original.html`, with the historical hashes identified in its methods. The neural card now names the trained unit precisely as a speaker–listener culture. A dated Silent Bell methods clarification describes the existing incomplete-evidence decision order; experimental code and results remain unchanged.

## Support independent research

The interactive experiments remain freely accessible. If you'd like to help fund research time, computing resources, or development of further public experiments, you can support Josh voluntarily on **Cash App: [$Uberbestest1](https://cash.app/$Uberbestest1)**.

This is personal support for independent work, **not a charitable or tax-deductible contribution**. There is no paywall, donor-only research access, or promise of a financial return. No unsolicited outreach is part of this.

## Why this exists

Reading a claim and operating its mechanism are different experiences. We want both available: the question that motivated an instrument, the choices it lets you make, and the ways a conclusion can stop being warranted. The interesting part is often the edge of the result.

**Observed / inferred / unknown stay separate.** Re-running the same author's tests does not make the result independently validated. A toy model is not a social-science finding. A prepared protocol is not an executed experiment. A frozen viewer is not a live neural trainer.

**Scope of the public release:** only the reviewed web exhibits and their public methods notes. Private Continuity work, Mirror Node internals, personal correspondence, credentials, and restricted research remain outside this repository. The larger private Nine Messages evidence package and checkpoints are **not** published here.

**About the newest demo:** The Silent Bell is a synthetic control-preservation demonstration, not a production SAAC implementation or a model-agent trial. Both assumption-breaking false approvals are published. The shopping goblins use deterministic scripts rather than outside LLMs. The older October 21 Who Gets the Cart? pilot still has **zero independent model-agent runs**, and its external starter schedule remains unexecuted.

**How to preview:** from the repository root run `python -m http.server 8000`, then open `http://localhost:8000/`. These exhibits have no remote runtime dependencies. A browser may have different file-URL or download restrictions; see each method page.

**Reuse:** no open-source license has been selected for the collected exhibits. Public access is not a license to reuse.

_Keep the evidence. Name the bridge. Return the counterexample._
