"""Reusable AI image formula locking one face, for make.fun.

Mechanism memo: the brief is an evidence format, so the 1000-char
budget is filled with proof, not padding — one named character
with three unchangeable face anchors (left cheek mole, amber eyes,
silver streak), a fill-in template that puts the lock first and
the scene last, the same character written into three scenes, and
a five-point checklist that catches likeness drift, light mismatch
and palette creep, with the fix rule stated at the end.
"""

import os

ENTRY = """SAME FACE, EVERY SCENE — reusable formula
LOCK (never edit): "Mira, 34, oval face, left cheek mole, amber eyes, black bob with one silver streak; flat gouache, teal-and-ochre palette, soft window light from camera-left, gentle shadows."
TEMPLATE: [LOCK] + [SCENE: place + action] + [OUTFIT] + "same face, same mole, same silver streak, no other people, no text."
SCENE 1: Mira in a rainy Jakarta warung, yellow raincoat, holding kopi tubruk.
SCENE 2: Mira on a night train, green cardigan, reading by the window.
SCENE 3: Mira at a dawn fish market, denim jacket, lifting a silver mackerel.
CHECK before accepting: 1) mole on HER left cheek? 2) silver streak visible, same side? 3) light still from camera-left, shadows soft? 4) palette only teal/ochre + outfit accent? 5) face shape/age unchanged vs Scene 1? Any "no" = regenerate with LOCK first, scene last; never fix drift by adding new face words."""


def main():
    assert 1 <= len(ENTRY) <= 1000, "entry must fit the 1000-character cap"
    assert ENTRY.count("Mira") >= 4, "same named character in every scene"
    assert "silver streak" in ENTRY, "face anchor stays locked"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
