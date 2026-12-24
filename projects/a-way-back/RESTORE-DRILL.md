# Try the way back

Do this before a crisis. Keep the original conversation and files untouched.

## Prepare a small check

Choose one current project from your private packet. Before opening the fresh conversation, write a short answer key for yourself:

- Who did what, including one attribution you previously corrected.
- One completed step and the source that supports it.
- One pending decision or unanswered question.
- Where an important artifact is saved, or that it is missing.
- One meaningful shared reference and its intended meaning.
- One fact the packet does not establish.

Keep the answer key outside the packet you give the fresh conversation. For a ready-made fictional exercise, use [examples/harbor-walk/packet](examples/harbor-walk/packet/) and keep [its answer key](examples/harbor-walk/ANSWER-KEY.md) to yourself until after the attempt. This is a practice exercise, not a benchmark of general memory or intelligence.

## Check the files first

If you used `backup.py`, verify the snapshot and restore into a new folder using the README commands. If you used a manual copy, reopen the copied files and note exactly what you inspected. Keep the distinction in your receipt.

## Start from the packet

Use a new conversation without manually adding the answer key. If the platform may carry memory across chats, record that limitation; an apparently new chat is not proof of an empty context.

Give it the restored `START-HERE.md`, `CONTEXT.md`, `SOURCES.md`, and the relevant source files. A model cannot inspect a local path merely because you type the path into chat. Upload the files or paste their contents when direct file access is unavailable.

Ask it to explain where you left off, cite the sources for its account, identify uncertainties, and suggest the next step without taking external actions. Then ask the questions from your answer key.

## Compare before continuing

Record each answer as supported, incorrect, or unresolved, and note its source. Check that the model preserved the deliberately unknown item. A plausible guess is a miss. A correct fact without the requested source needs a provenance correction.

If something goes wrong, keep the original attempt and improve the packet or the recovery instructions. Do not repeatedly retry until one agreeable answer appears and report only that answer. An honest failed drill tells you what to preserve better.

Save a dated receipt outside the packet:

```text
Packet/snapshot name:
Date and model/service:
File check performed and actual result:
Context or memory that may have remained available:
Questions asked:
Supported / incorrect / unresolved answers:
Missing files or meanings:
Corrections made after the attempt:
Can we continue this project from this packet? Why or why not?
```

A good result supports recovery of this project with this packet and setup. It does not prove that every past conversation or a provider's internal model state has been restored.
