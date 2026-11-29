# Read Good — Phase 1 human preview

[Practice reading](index.html) · [Human testing guide and limits](method.html) · [Blank testing sheet](testing-notes.txt)

**Published for human testing, not validated learning outcomes.**

Read Good is a local-first reading tool: one interactive sentence, word and
sentence playback, freely selectable ability-based collections, adjustable text,
speech speed and contrast, and optional on-device recognition. No microphone
success is needed to continue. The interface has no age-specific learner paths.

`index.html` is a standalone export with the reviewed production JavaScript,
CSS and variable font embedded. It requires no external runtime assets or model
service. The only saved data are reading preferences in browser localStorage.
Ordinary static hosting is separate from application data collection.

## Lineage and reproduction

- Reading repository: `uberbestest/Reading-Practice-MVP`.
- Original MVP: `e160cee6c8149d832598f30cb84d184899e0aa13`.
- Retained Phase 1 review: `53d16d41fe4ac6341a2462eb702894fd655cb655`.
- The review branch remains separate from the original repository's main branch.
- `release.json` records the HTML, production JS/CSS and font SHA-256 values.
- `.publishing/read-good/package.py` exports a supplied reviewed Vite `dist/`.
  It inlines assets, adds release metadata and a no-JavaScript fallback, and
  preserves the app implementation. The reading preview ZIP supplied in the
  original project review includes the editable source and build instructions.

Re-export after building the matching source:

```sh
python .publishing/read-good/package.py --dist /path/to/reading/dist --source-commit FULL_REVIEW_SHA
```

## Evidence boundaries

The source review passed 5 unit checks and 31 browser checks, with zero findings
across 18 axe scans. These are same-author implementation checks. Successful
speech paths use browser API doubles; native local English synthesis and local
recognition were unavailable in that environment. Device audio, screen readers,
learner usability and actual on-device processing need human review.

The 500 original Beginner sentences are retained. Intermediate (20) and Mastery
(16) are starter collections, not validated reading grades or a complete course.
No human testing results are claimed in this release.

The lab publication check is `.publishing/read-good/verify.py`. It exercises the
actual standalone page, gallery link, local font and zero external runtime
requests at 320, 390, 820 and 1440 pixels, plus accessibility and privacy gates.
The published `verification.json` is the local receipt. The release workflow
retains separate local and live receipts as its artifacts; each names its scope.

## Rollback

Revert the lab commit that introduces this directory and the two gallery links.
The original reading repository is not merged or modified by lab publication.
The lab baseline before this addition is
`a659f9621623015ede78d84b420b2cb2e561a3e7`.

Font: Nunito Sans, SIL Open Font License (`OFL.txt`). Third-party React notices
are in `THIRD-PARTY-NOTICES.txt`. No new open-source license is selected for the
original application merely by making this preview available.
