# Read Good — illustrated storybook v0.5.0

Open `index.html`, or use the lab project card. Beginner now follows the supplied richly illustrated storybook direction: moonlit library, tactile open book, real interactive words, an integrated optional meaning card, header controls and Back/Next navigation. The lamp story opens first. Eight local WebP assets are embedded; there are no runtime image requests or generation services. Artwork provenance is in `storybook-art.json`. The app is a standalone HTML document with inline JS, CSS, font, static WebP artwork, SVG icons and authored content; it requires no runtime network requests. `method.html` is the human testing guide. `content-review.html` and its two downloadable JSON files make all sample text, sense bindings, definitions, examples, questions and evidence independently reviewable. `comparison.html` shows Beginner v0.4.0 against v0.5.0 at desktop and phone widths; phone/tablet views are linked in the guide.

The pilot covers three Beginner storybook pages, three Medium activity-book pages, three Hard magazine stories and four Expert practical documents. It has 47 local senses, 50 bindings and 20 optional questions. Meanings are context-bound, sometimes occurrence-specific; there is no fallback dictionary. Unsupported words state the coverage limit. The original library is retained separately (500/20/16/8 items) without implied support coverage. Draft independent literacy review is pending; no validated grades, curriculum or outcomes are claimed.

Optional support never gates Next. Only per-level sizes, speech speed and contrast persist. No answers, selected words, recordings or attempts are stored. Playback accepts only localService English voices. Optional recognition requires explicit on-device availability and processLocally, with no remote fallback or language-pack install. Real audible output, assistive technology and actual browser/OS processing require device review.

## Reproduce

From a tested Reading-Practice-MVP checkout, run `npm ci`, `npm test`, `npm run build`. Then run:

```
python3 .publishing/read-good/package.py --dist /path/to/reading/dist --source-commit FULL_REVIEW_SHA --checks /path/to/source-checks.json
python3 .publishing/read-good/verify.py --output-dir /tmp/read-good-local --axe-path /path/to/axe.min.js
```

The package script embeds exact source resources and records hashes/provenance in `release.json`; it copies the independent review artifacts as separate files. The verify harness exercises all 13 readings, four viewport widths, meanings, optional wrong-answer continuation, semantic schedule/time selection, preferences, contrast, keyboard, local recognition gate, offline reading, gallery links and content review. CI additionally matches live file hashes to the exact checkout and operates the deployed page. These are same-lab checks, not independent human review.

## Rollback

Prior lab commit: `927fe165432eceb8403fa6e713af577de48ffb3c`.
Prior source: `e75f7893ff805dd35cf25b436c73e2467c4e23fa`.
Recover by reverting the storybook publication commit and pushing the revert, preserving shared history. Full source/lab baseline bundles and the previous HTML are retained in `/workspace/read-good-storybook-delivery/baseline/`. The reading main branch and inaccessible Windows checkout were not modified. Current source stays on `design/read-good-illustrated-storybook`.
