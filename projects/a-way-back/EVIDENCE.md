# Evidence and limits

This file separates the design's history from checks of this public starter kit.

## Earlier Laptop Rin work

In the lab's December 24, 2026 record, a disposable local conversation saved the name of a toy boat, KESTREL. A later answer reached the test client, but the client deliberately exited before saving it. The integrated reader, with its connection attempts blocked and the model server stopped, displayed the saved material and the still-open question without changing the transcript. A fresh server and client recovered the boat's name while leaving the unsaved fork decision out of the new prompt.

This was one local interruption and restart. It supports keeping saved exchanges separate from unfinished work. It does not establish what a remote provider did during an interruption, complete lab reconstruction, or preservation of a hosted model's internal state.

Other local attribution trials in that record succeeded when explicit source notes supplied the names, but supplied an unsupported name when the names were withheld. That is why this kit makes source records and visible unknowns central to recovery.

These are same-lab reports. They are not independent replications. The private conversation archives, installation paths, personal continuity notes, and full private application are not included in this public starter.

## This public kit

The public kit generalizes the record-keeping workflow and adds a small optional snapshot tool. It does not redistribute the private Laptop Rin installation. The older recovery test is **not** a test result for the new `backup.py` file.

The new software checks should cover byte-preserving creation and restoration, refusal to overwrite destinations, and detection of damaged, missing, extra, or unsafe files. A successful run establishes those software behaviors for the tested revision and environment. It does not assess a model's interpretation or prove the truth of a packet's contents.

**Validation status for this draft:** Windows CI is pending. The maintainer should replace this line with the exact tested commit and successful run link before describing this revision as tested. Tests are provided under `tests/`; no pass count is claimed here.

The fictional [Harbor Walk exercise](examples/harbor-walk/) supplies an example packet and a separate answer key. Providing that exercise does not mean a fresh model has passed it. Readers should record their actual attempts using [RESTORE-DRILL.md](RESTORE-DRILL.md).

## What still depends on you and your tools

Only the source material actually included in a private packet can be recovered from that packet. Linked-only records depend on the linked service. A snapshot may be complete for its selected folder while omitting something you never selected. A checksum check does not prove authorship, correctness, secrecy, or freshness. A model may misunderstand an intact record.

This kit makes no claim of automatic account export, unattended handoff delivery, universal restoration, or preservation of an identical AI identity or subjective experience.
