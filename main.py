"""One Formula, Same Face: writes the reusable AI image recipe to entry.txt.

The recipe locks face, style and light in verbatim blocks, then varies only
named slots (pose, wardrobe, camera, scene) across three example scenes.
"""

import os

ENTRY = """NARA LOCK - reuse: swap [NAME/FACE] only.
FACE (verbatim): Nara, 28, oval face, cheekbones wider than jaw; almond dark-brown eyes 34mm apart; straight low brows; narrow straight nose, rounded tip; full lower lip, small chin cleft; warm olive skin, visible pores, mole left cheek; black centre-part hair, temple hairline peaks.
STYLE+LIGHT: 35mm editorial photo, muted teal/amber, fine grain; key camera-left 45deg, 5600K; rim right 3200K; contrast 4:1, shadows open.
TEMPLATE: '[FACE]+[STYLE+LIGHT], [POSE=three-quarter, chin level], [WARDROBE=cream knit], [CAMERA=85mm f/2.8 eye-level], [SCENE=plain studio], seed 4217, 4:5, photoreal, no text.'
SCENES: 1 Studio, cream knit. 2 Rainy Tokyo street, red coat, same key/rim. 3 Desert dawn, linen shirt, same palette/grain.
CHECK pass/fail: eye shape/spacing same; mole+cleft present, no likeness drift; hands 5 fingers, no fused joints; light from left; teal/amber only; grain even, no plastic skin. Fail = regenerate, change scene slot only.
"""


def main():
    # Gate is 1-1000 characters including the trailing newline.
    assert 850 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
