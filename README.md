[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Mitselwixel/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/Mitselwixel/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

# Scene-Locked: The Milo Animation Formula

A production-ready prompt formula for AI animation video of "Milo the
Orange Cat and the Rain Lantern" — the text a studio hands to a model
so character, sound, and visual quality hold steady scene after scene,
from the first rainy street to the lantern's glow.

`main.py` (stdlib-only Python) writes the formula to `/output/entry.txt`
(989 chars, inside the 1–1000 gate).

## How to use

Paste the whole text to your video model. For every scene, paste the
`[LOCK]` block verbatim and change only the `[SCENE]` line:

- `[LOCK]` — Milo's design, fixed word for word in every shot: small
  orange tabby, round face, big amber eyes, white chest patch, pink
  nose, short tail, head:body 1:1.2, soft 3D Pixar-style fur.
- `SOUND` — one bed for the whole film: gentle piano, steady rain,
  lantern hum at 60Hz, no dialogue; rain at −12dB, hum swells to +6dB
  at the glow.
- `CHAIN` — Midjourney v6 stills (`--ar 16:9 --style raw --seed 42`)
  → Runway Gen-4 (24fps, 1080p, motion 5, camera-lock on) → Topaz
  Video AI 4K upscale → DaVinci Resolve teal-shadow/orange-highlight
  grade.
- `SCENES` — five timed shots (6s + 5s + 6s + 6s + 7s = 30s):
  rainy street → alley puddle → lantern found → carry home → the glow.
- `RULE` — never rewrite `[LOCK]`; a drifting frame is regenerated
  with the same seed and the same lock, never by rewording.

## Design

Each clause removes a failure mode seen in multi-scene AI animation:

1. **One lock, pasted verbatim.** Character drift comes from
   re-describing the cat per scene; a single frozen block removes
   that freedom entirely.
2. **Proportions pinned numerically.** Head:body 1:1.2 plus the
   named markings (white chest patch, pink nose, short tail) give
   the model checkable facts, not vibes.
3. **Sound as a bed, not per-scene choices.** Piano, rain, and the
   60Hz lantern hum run under every scene with stated levels, so
   the mix cannot wander between shots.
4. **Tool chain with settings, not names.** Each tool carries its
   parameters (seed, fps, resolution, motion, grade), so a stranger
   can run it without asking a question.
5. **Camera language per scene.** Dolly-in, low angle, close-up,
   crane-up, wide shot — the shot list is part of the formula, so
   the look stays coherent from first frame to last.
6. **Drift policy.** Regenerate with the same seed instead of
   tweaking wording: the fix for a bad frame is defined in advance.

## Run

```sh
python3 main.py   # writes /output/entry.txt (989 chars)
```
