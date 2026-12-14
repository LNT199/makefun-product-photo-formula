import os
from pathlib import Path

ENTRY = "FORMULA (swap brackets only): Studio e-commerce photo of [PRODUCT: material, colour, size], centred, filling 80% of 4:5 frame, label to camera, on [SURFACE] against seamless [BACKGROUND] sweep. ANGLE [45° three-quarter/eye-level/flat-lay]; LENS 85mm f/8, front-to-back sharp; LIGHT large softbox 45° upper-left, white fill card right, rim light behind, one soft shadow falling right, 5500K true colour; STYLE photoreal, crisp label text, clean reflections, no hands/props/text/watermark/duplicates. NEGATIVE: warped label, doubled cap, room reflections. EXAMPLE: matte-black 350ml steel bottle on wet slate, warm-grey sweep, 45° hero, droplets sharp, label readable. RULE: change product/surface/background only; light, lens, crop never move, so the whole catalogue matches."


def output_path():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if target.endswith(".txt"):
        return Path(target)
    return Path(target) / "entry.txt"


def main():
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
