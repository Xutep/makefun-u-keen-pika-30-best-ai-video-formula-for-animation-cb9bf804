#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Deterministic, stdlib-only. Writes the repeatable formula to /output/entry.txt.
The gate requires 1-1000 UTF-8 characters, not only whitespace.
"""

import os

FORMULA = (
    "LOCKED-CHARACTER FORMULA FOR AI ANIMATION VIDEO\n"
    "1. CHARACTER LOCK: write the sheet once, paste it verbatim everywhere. "
    "Milo: small orange tabby, big green eyes, blue knitted scarf. Seed 42 fixed. "
    "Same ref image every scene.\n"
    "2. PROMPT TEMPLATE: '[STYLE] [SHEET] [ACTION] [SETTING] [LIGHT] [CAMERA] --seed 42 --ar 9:16'. "
    "STYLE: Pixar 3D, soft warm light. CAMERA: slow push-in, 24fps.\n"
    "3. TOOL CHAIN: image model: sheet + ref image; image-to-video, seed locked, ref image in; "
    "voice clone, one voice/character; one CapCut/DaVinci preset.\n"
    "4. SOUND LOCK: Milo's warm meow = one cloned voice. "
    "Rain loop + gentle piano, same track, -14 LUFS.\n"
    "5. SCENES - Milo and the Rain Lantern: S1 Milo walks in gentle rain, lantern unlit. "
    "S2 lantern lights warm gold, rain turns to sparkles. S3 Milo shares the light under one umbrella.\n"
    "6. CONSISTENCY: check frames vs the sheet (eyes, scarf, fur). "
    "Drift? Regenerate, same seed + ref image; never rewrite the sheet. "
    "Last frame of a scene = first frame of the next."
)


def main() -> None:
    text = FORMULA.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of gate range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
