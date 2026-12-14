#!/usr/bin/env python3
"""Lock the Character, Lock the Look — writes one reusable AI video formula.

Stdlib only. Writes the formula (<=1000 chars) to /output/entry.txt.
"""
import os

FORMULA = (
    "FORMULA: 'MIRA & THE RAIN LANTERN' — 60s, 6 shots, flat vector, "
    "dusk palette.\n"
    "1 LOCK: Mira, 9, round face, grey bob + copper streak L, triangle "
    "freckles, mustard coat, red boots, 3:4 head:body. Ref: front/3-4/"
    "profile + smile/frown/gasp. Anchor every prompt: 'Mira, grey bob "
    "copper streak, mustard coat red boots'. Seed 4177; ref img first "
    "frame; LoRA 0.65.\n"
    "2 SHOT: [Mira + action] + [camera: low/wide/close] + [light: lantern "
    "dusk] + [style: flat vector] + NEG 'extra fingers, warped face, "
    "changed coat'.\n"
    "3 KEEP: same seed + ref every shot; wardrobe, props, bg locked per "
    "scene; match-cut on motion; 24fps; 0.5s overlap.\n"
    "4 SOUND: voice 'bright girl, 140wpm, 220Hz'; max 8 words/shot; "
    "viseme check per line; rain -18dB; music-box motif; SFX per beat.\n"
    "5 QC: upscale 2x, interp 2x, deflicker; fix face/hands first; export "
    "1080x1920 24fps H.264.\n"
    "6 FIX: drift = ref 0.8; wobble = re-record line; flicker = seed + "
    "denoise 0.3; coat shift = re-anchor hex."
)


def main():
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, f"formula is {len(text)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
