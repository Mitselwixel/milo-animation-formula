#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the production-ready prompt formula for AI animation video of
"Milo the Orange Cat and the Rain Lantern" to /output/entry.txt.
Stdlib only. The formula is the text a studio hands to a model: a
verbatim character-lock block pasted into every scene prompt, a sound
bed, a concrete tool chain with settings, and a scene-by-scene
application from the first rainy street to the lantern's glow.
"""

import os

FORMULA = (
    "MILO FORMULA \u2014 paste [LOCK] into every scene prompt; change only [SCENE].\n"
    "LOCK: Milo, small orange tabby, round face, big amber eyes, white chest patch, pink nose, short tail, head:body 1:1.2; soft 3D Pixar-style fur, warm palette, same design every shot.\n"
    "SOUND: gentle piano + steady rain on rooftops, lantern hum 60Hz; no dialogue; rain -12dB, hum +6dB at glow.\n"
    "CHAIN: Midjourney v6 --ar 16:9 --style raw --seed 42 (stills) > Runway Gen-4, 24fps, 1080p, motion 5, camera-lock on > Topaz Video AI 4K upscale > DaVinci Resolve: teal shadows/orange highlights grade.\n"
    "SCENES: 1 6s Rainy street: Milo under awning, neon reflections, slow dolly-in. 2 5s Alley puddle: ears perk at lantern glint, low angle. 3 6s Lantern found: warm glow blooms, close-up on amber eyes. 4 6s Carry home: lantern swings, rain softens, crane-up. 5 7s Glow: whole street lit amber, wide shot, hum swells, fade out.\n"
    "RULE: never rewrite LOCK; if a frame drifts, regenerate with same seed + LOCK, never tweak wording."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)
    print(f"wrote {path} ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
