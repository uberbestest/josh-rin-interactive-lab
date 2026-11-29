# Read Good — four-level human preview

[Practice reading](index.html) · [Human testing guide and limits](method.html) · [Blank testing sheet](testing-notes.txt)

**Published for human testing, not validated learning outcomes.**

Read Good is a local-first reading tool: one interactive sentence or paragraph, word and
whole-text playback, four distinct reading presentations, adjustable text,
speech speed and contrast, and optional on-device recognition. No microphone
success is needed to continue. The interface has no age-specific learner paths.

`index.html` is a standalone export with the reviewed production JavaScript,
CSS and variable font embedded. It requires no external runtime assets or model
service. The only saved data are reading preferences in browser localStorage.
Ordinary static hosting is separate from application data collection.

## Lineage and reproduction

- Reading repository: `uberbestest/Reading-Practice-MVP`.
- Original MVP: `e160cee6c8149d832598f30cb84d184899e0aa13`.
- Retained four-level source review: `2cfb73c6dd8178b234f899b66ecd768e74df16d9`.
- The review branch remains separate from the original repository's main branch.
- `release.json` records the HTML, production JS/CSS and font SHA-256 values.
- `.publishing/read-good/package.py` exports a supplied reviewed Vite `dist/`.
  It inlines assets, adds release metadata and a no-JavaScript fallback, and
  preserves the app implementation. The matching editable source and build instructions are retained in the
  four-level review package. The published HTML contains the full client bundle.

Re-export after building the matching source:

```sh
python .publishing/read-good/package.py --dist /path/to/reading/dist --source-commit FULL_REVIEW_SHA
```

## Evidence boundaries

The source review passed 7 unit checks and 41 browser checks, with zero findings
across 34 axe scans. These are same-author implementation checks. Successful
speech paths use browser API doubles; native local English synthesis and local
recognition were unavailable in that environment. Device audio, screen readers,
learner usability and actual on-device processing need human review.

Beginner has large storybook print and the 500 original short sentences. Medium
has moderate blue-page type and the 20 former Intermediate sentences. Hard
preserves the prior style and 16 former Mastery sentences. Expert uses ordinary
system text and eight original paragraphs of 76–82 words. The three later
collections are starter material, not validated reading grades or a full course.
Text sizes are stored per level; speed and contrast are shared. All levels are
freely selectable without age routing or microphone completion requirements.
No human testing results are claimed in this release.

The lab publication check is `.publishing/read-good/verify.py`. It exercises the
actual standalone page, gallery link, local font and zero external runtime
requests at 320, 390, 820 and 1440 pixels, plus all four presentations, their descending
size progression, normal Expert paragraph text, accessibility and privacy gates.
The published `verification.json` is the local receipt. The release workflow
retains separate local and live receipts as its artifacts; each names its scope.

## Rollback

Revert the lab commit that introduces the four-level update to recover the
previous human preview.
The original reading repository is not merged or modified by lab publication.
The lab baseline before the four-level update is
`bb458af1422b566e1da8116c6048fef57709f2c7`.

Font: Nunito Sans, SIL Open Font License (`OFL.txt`). Third-party React notices
are in `THIRD-PARTY-NOTICES.txt`. No new open-source license is selected for the
original application merely by making this preview available.
