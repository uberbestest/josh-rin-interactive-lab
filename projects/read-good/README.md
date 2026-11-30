# Read Good — natural narration and clean artwork v0.6.0

Open `index.html` through the lab. The app embeds its code, text, font and eight
illustrations; finished MP3s live beside it under `audio/`. `offline.html` embeds
all audio as well, for a single-file download. `method.html` is the human testing
guide, `audio-review.html` the listening review, and `comparison.html` shows the
previous labeled artwork alongside the clean current composition. Phone, tablet
and desktop screenshots are linked from the guide.

A pregenerated Kokoro-82M narrator replaces browser speech by default. Its 1,422
shared recordings cover 557 reading items, 3,548 selectable-word occurrences,
47 contextual definitions, 47 examples and 20 questions with explanations.
Narration is synthesized; human listening review for warmth, performance,
pronunciation and literacy suitability remains pending. No studio approval or
learner outcomes are claimed. No voice model, credentials or speech service runs
in the app. Browser speech remains selectable and an automatic local-only fallback.

Illustrations have no visible vocabulary labels or bounding rectangles. Object
shapes are pointer/keyboard targets; selection adds a faint wash and keyboard
focus follows the contour. Definitions stay in the consistent external panel.
All four reading environments, readable print, speed/pitch control, high contrast,
optional activities, microphone-free use and keyboard navigation remain available.

The pilot still has 13 authored guided samples and 47 local senses. The 544-item
original library is retained separately without implied definition/question
coverage. Only text, speed, narrator and contrast preferences persist; no answers,
word history, recordings or attempts. Static hosting can log asset requests; the
full offline HTML requires no runtime network. Browser speech accepts localService
English voices only; recognition requires explicit processLocally availability.

## Reproduce

From the tested Reading-Practice-MVP review branch run `npm ci`, `npm test`,
`npm run build`. Finished audio is already committed; no generation is needed.

```
python3 .publishing/read-good/package.py --dist /path/to/reading/dist --source-commit FULL_REVIEW_SHA --checks /path/to/source-checks.json
python3 .publishing/read-good/verify.py --output-dir /tmp/read-good-local --axe-path /path/to/axe.min.js
```

The packager exports exact resources and hashes, same-origin audio and a full
embedded offline HTML. Verification checks every local audio hash and embedded
clip, operates real MP3 playback and the offline pack, tests all 13 readings at
four widths and runs accessibility checks. CI matches live core files and six
representative MP3s to the checkout, then operates the deployed page. This is
same-lab implementation evidence; ear review and assistive-technology review
remain open. Source docs/NARRATION.md describes development-only asset authoring.

## Rollback

Verified prior lab: `7fe450b40c22b013d83c967acbbc4cec304a437f`.
Verified prior source: `a4d41a704be807796ff1dcae3d8708f816a94190`.
Restore v0.5.0 by an ordinary revert of the v0.6.0 lab publication commit, then
push the revert. Baseline bundles and the former HTML are preserved in
`/workspace/read-good-narration-delivery/baseline/`. Source is isolated on
`design/read-good-natural-audio`; the reading main branch is unmerged and the
inaccessible Windows checkout has not been changed.
