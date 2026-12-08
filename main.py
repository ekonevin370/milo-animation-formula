#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula to /output/entry.txt (UTF-8, 1-1000 chars).
No network, deterministic.
"""

import os

FORMULA = (
    "SCENE-LOCKED MILO FORMULA. LOCK (paste verbatim, every scene): "
    "'Milo, same orange tabby cat, cream belly, green eyes, red scarf, "
    "3:4 proportions, soft 3D Pixar style, warm lantern light, rainy night.' "
    "TEMPLATE: [LOCK] + Scene N: <action> + camera <shot> + sound <SFX> + "
    "light <lantern glow>. WORKFLOW: 1) lock sheet: front/side/back refs + "
    "palette; 2) storyboard 6 scenes; 3) generate each from LOCK, seed 42; "
    "4) reject any frame where scarf, eyes, stripes or proportions drift; "
    "5) upscale + grade once. TOOLS: Midjourney v6 (seed 42, --ar 16:9, --style raw) "
    "stills; Runway Gen-3 image-to-video, camera lock, for motion; "
    "ElevenLabs one voice, rain + purr bed at -14 LUFS; CapCut LUT "
    "'Lantern Warm', grain 8. SCENES: 1 rainy street, Milo shakes off rain; "
    "2 finds lantern, glow catches scarf; 3 lantern lights alley, eyes "
    "reflect; 4 rain eases, purr + drip SFX; 5 lantern lifts, warm pool "
    "spreads; 6 glow fades, Milo curls by lantern. Same LOCK, seed, LUT "
    "every scene - drift is a fail, not a style."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
