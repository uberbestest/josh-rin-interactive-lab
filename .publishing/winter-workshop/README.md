# Winter workshop artwork

This is a seasonal adaptation of the lab's original, code-drawn SVG workshop.
It keeps the familiar pixel characters and warm lights, adds snow beyond the
window, and puts Puddle on a little tabletop bridge. The goblins have spare
planks and a breadstick ledger. Pumpkin Rin remains, with a mint winter scarf.

Regenerate from the repository root:

```sh
python3 .publishing/winter-workshop/draw_room.py
```

Output: `assets/lab/winter-workshop.svg` (1200 × 440 view box).

The generator uses only Python's standard library. It has no network access,
randomness, fonts, external images, or dependencies. All artwork is decorative;
the chalkboard is a sketch of the bridge, not a research result. The original
Halloween source and illustration are preserved separately.
