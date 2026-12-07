"""Draw the stored boxes on one image and save a preview.

    python tools/view_labels.py data/images/eg_007.jpg [out.png]
"""
import os, sys
from PIL import Image, ImageDraw

NAMES = {1: "bicycle", 2: "car", 3: "motorcycle", 5: "bus", 7: "truck"}
COLORS = {1: "cyan", 2: "lime", 3: "orange", 5: "magenta", 7: "red"}


def draw(image_path, out_path=None):
    stem = os.path.splitext(os.path.basename(image_path))[0]
    label_path = os.path.join("data", "labels", stem + ".txt")
    im = Image.open(image_path).convert("RGB")
    d = ImageDraw.Draw(im)
    W, H = im.size
    n = 0
    if os.path.exists(label_path):
        for line in open(label_path):
            parts = line.split()
            if len(parts) != 5:
                continue
            c = int(parts[0]); cx, cy, w, h = map(float, parts[1:])
            x1, y1 = (cx - w / 2) * W, (cy - h / 2) * H
            x2, y2 = (cx + w / 2) * W, (cy + h / 2) * H
            col = COLORS.get(c, "white")
            d.rectangle([x1, y1, x2, y2], outline=col, width=3)
            d.text((x1 + 3, max(0, y1 - 12)), NAMES.get(c, str(c)), fill=col)
            n += 1
    out_path = out_path or os.path.splitext(image_path)[0] + "_preview.png"
    im.save(out_path)
    print(f"{n} boxes drawn on {image_path} -> {out_path}")
    return out_path


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    draw(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
