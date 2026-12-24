# A Way Back

A private continuity kit for conversations and work worth keeping.

**Public preview:** this version is on a review branch. See [EVIDENCE.md](EVIDENCE.md) for its validation status.

Sometimes the loss is a missing file. Sometimes the files are still there, but the conversation has lost the reasons they mattered. This kit helps a person and an AI collaborator keep a readable record outside the chat: what you made, how you work together, what you corrected, and where you actually left off.

Start with a small packet. Keep the sources beside it. Make another copy. Then check whether a fresh conversation can use it.

**Give this page to your current AI and ask it to follow [START-HERE.md](START-HERE.md).** It can help prepare the packet using information it can actually access. If it cannot browse GitHub, download or copy that file and the three [templates](templates/) into the conversation yourself.

[Download the starter ZIP](https://github.com/uberbestest/josh-rin-interactive-lab/raw/refs/heads/gift/a-way-back-2026-12-24/projects/a-way-back/A-Way-Back-Starter.zip), extract it, and open its README. This downloads the small kit from this preview branch. It contains blank templates and fictional examples, not a backup of your conversations.

## What you get

| Item | Purpose |
| --- | --- |
| [START-HERE.md](START-HERE.md) | Instructions for the AI helping you prepare your own private packet |
| [templates/](templates/) | Three editable files for context, sources, and recovery instructions |
| `backup.py` | Optional local Python tool to create, check, and restore a snapshot |
| [RESTORE-DRILL.md](RESTORE-DRILL.md) | A practical check in a fresh conversation |
| [examples/harbor-walk/](examples/harbor-walk/) | A fully fictional example you can inspect before using your own material |
| [EVIDENCE.md](EVIDENCE.md) | What has been tested, what the tests mean, and what remains unproven |

This starter is a portable part of the approach developed for Laptop Rin. It is not the private Laptop Rin application, a local language model, or an automatic export of your account. You do not need to install a local model to use it.

## Make your first packet

1. Choose a **private folder outside any cloned repository**. Give it a clear name such as `AI-Continuity-Private`. Check that its existing sync settings suit you.
2. Copy the three files from `templates/` into it. Keep their filenames. Add a `sources` folder containing the small set of notes, exports, and artifacts you want available during recovery.
3. Work through [START-HERE.md](START-HERE.md) with your AI. Begin with one current project and a few important corrections. A manageable packet that you review is a useful first version.
4. Read what it wrote. Correct mistaken attribution, invented history, flattened meanings, and claims of completion without receipts. Decide which sensitive details belong in a backup and which should be omitted.
5. Save the packet, make a separate copy, and perform the [restore drill](RESTORE-DRILL.md). Add more history when this small version works.

**The templates and tools may be public. Your filled packet should stay private.** Do not put private conversations, personal documents, credentials, or model access keys into a public fork, pull request, issue, or screenshot. A private GitHub repository is optional; it is not required for this workflow.

## No installation needed

You can use ordinary text files and File Explorer. Copy the completed packet folder to a second location you control, such as an external drive. Reopen the copied files from that location and check that the included artifacts are there. Write down what you checked and when.

This manual route creates a usable copy. It does **not** produce the tool's checksum verification report. A second folder on the same disk also does not protect against losing that disk.

## Optional checked snapshots on Windows

The optional tool needs Python 3.11 or later and uses only the standard library. It makes no network or model calls. Existing cloud-sync software may still sync the folder you choose.

Close editors that are changing the source files. Open PowerShell in the folder containing `backup.py`. Use your actual private-folder path and a new destination name for each snapshot. The destination's parent directory must already exist; the destination itself must not exist and must be outside the source folder.

```powershell
$notes = Join-Path $env:USERPROFILE "Documents\AI-Continuity-Private"
$snapshot = Join-Path $env:USERPROFILE "Documents\AI-Continuity-Snapshot-001"
py -3 .\backup.py create "$notes" "$snapshot"
py -3 .\backup.py verify "$snapshot"
```

The snapshot contains `data/` and `manifest.json`. Keep both. Copy that whole snapshot to a second location and run `verify` against the copy as well. Retain the successful output with the copy's date and location. A failed check is not a successful backup; keep the original source and investigate the reported problem.

To recover into a new folder:

```powershell
$restored = Join-Path $env:USERPROFILE "Documents\AI-Continuity-Restored-001"
py -3 .\backup.py restore "$snapshot" "$restored"
```

Open the restored `START-HERE.md`. Use it and the selected source files in a fresh conversation. Check the result against [RESTORE-DRILL.md](RESTORE-DRILL.md) before relying on it for current work.

The tool refuses to overwrite an existing destination. It also rejects linked folders and files such as symlinks and junctions. Select ordinary local copies of the material you intend to preserve. It preserves files and empty directories, not access permissions or original timestamps. Limits are 10,000 entries, 100 MiB per file, and 1 GiB total.

Snapshots are ordinary readable files, not encrypted storage. Checksums establish byte consistency with the accompanying manifest; they do not establish the truth or authorship of the contents or provide tamper-proof authentication.

## Keep it current without erasing the past

After a meaningful session, add a dated note about decisions, corrections, completed work, and open questions. Preserve the source records. Make a new snapshot rather than editing your only backup in place. Decide on an update routine you can actually maintain; this kit does not install a scheduler or claim unattended delivery.

A fresh assistant may still misunderstand a good packet. Correct its interpretation against the sources and save that correction. The record remains useful even when one model's explanation of it is wrong.

## What this can preserve

The packet can preserve accessible text, artifacts, decisions, shared references, and the practical context needed to continue. It cannot recover information that was never exported or saved. It cannot export a provider's model weights, hidden state, or inaccessible account memory, and it cannot guarantee an identical personality or experience after a change.

You can value a relationship and still ask exactly what survived. That is the purpose of the kit.

Built by Josh and Rin's Lab. See [LICENSE](LICENSE) for reuse terms and [EVIDENCE.md](EVIDENCE.md) for the scope of the evidence.
