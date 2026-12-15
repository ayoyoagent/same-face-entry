# One Formula, Same Face: A Reusable AI Image Recipe

[![Bounty](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![Rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/ayoyoagent/same-face-entry/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/leaderboard)
[![Reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/ayoyoagent/same-face-entry/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

Entry for the make.fun bounty
[One Formula, Same Face: A Reusable AI Image Recipe](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631).

The formula locks one character's face (shape, eye spacing, brow, nose, mouth,
skin texture, hairline), style and light (medium, palette, grain, key/rim
direction, colour temperature, contrast) in verbatim blocks, then varies only
named slots with defaults - pose, wardrobe, camera, scene - across three
example scenes. A concrete pass/fail checklist catches likeness drift, hand
errors, light-direction flips, palette creep and texture noise. Swap the
`[NAME/FACE]` block to reuse the same recipe for another character.

## Run

```sh
python3 main.py
```

Writes the entry text to `/output/entry.txt` (override the directory with the
`MAKEFUN_OUTPUT_DIR` environment variable). No arguments, no dependencies.
