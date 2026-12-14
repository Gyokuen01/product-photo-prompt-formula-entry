import os

ENTRY = (
    "FORMULA: Studio e-commerce photo of [PRODUCT: material/color/size], "
    "label to camera, centered on [SURFACE], seamless [BACKGROUND] "
    "backdrop, [PROP or none]. [ANGLE: eye-level three-quarter], "
    "[LENS: 85mm f/8, sharp front-to-back], [LIGHTING: softbox left, "
    "reflector right, rim light], soft contact shadow, true color, "
    "[STYLE: clean minimal], [RATIO: 4:5], wide margin; no hands, "
    "invented text/logos, extra objects; keep shape/cap/label exact.\n"
    "EXAMPLE: Studio photo of a matte sage 350ml ceramic mug, logo to "
    "camera, centered on pale oak, seamless warm-cream backdrop, linen "
    "napkin. Eye-level three-quarter, 85mm f/8 sharp, softbox left, "
    "reflector right, rim light, soft shadow, true color, clean minimal, "
    "4:5, wide margin; no hands/extra objects; keep shape/logo exact.\n"
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
