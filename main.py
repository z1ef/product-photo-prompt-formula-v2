import os

ENTRY = """TEMPLATE: "studio e-commerce photo of [PRODUCT] in [COLOR], matte #F4F4F2 sweep, 85mm f/8 ISO100, 45°L-front 20° up, 75% height centered, key 5500K 45°L 60x90 softbox, fill R 1:2, rim top-back, feathered shadow R-back, edge highlight, no glare, WB 5500K sRGB true-color, 1:1 2048px, photorealistic ultra-sharp. Negative: hands/text/props/extras/blur/warp/color-cast. Swap only [PRODUCT]+[COLOR]."
EXAMPLE: "350ml anodized-aluminum bottle, knurled cap in matte black, matte #F4F4F2 sweep, 85mm f/8 ISO100, 45°L-front 20° up, 75% height centered, key 5500K 45°L 60x90 softbox, fill R 1:2, rim top-back, feathered shadow R-back, edge highlight, no glare, WB 5500K sRGB true-color, 1:1 2048px, photorealistic ultra-sharp. Negative: hands/text/props/extras/blur/warp/color-cast.\""""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
