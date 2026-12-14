# Product Photo Prompt Formula

Entry for [The Product Photo Prompt Formula on make.fun](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b).

![make.fun competition](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)
![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Gyokuen01/product-photo-prompt-formula-entry/rank.svg)
![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/Gyokuen01/product-photo-prompt-formula-entry/reward.svg)

`main.py` writes one reusable fill-in prompt formula for studio-quality
e-commerce product photos, plus one filled example, to `/output/entry.txt`.
Every photographic decision is a named slot: product, surface, background,
prop, angle, lens, lighting, style, and ratio, with a preserve-exact line
for shape, cap, and label. Swap one or two words per slot and the same
formula fits the next small product.

Run it with `python3 -P -s main.py`; set `OUTPUT_DIR` to write elsewhere.
