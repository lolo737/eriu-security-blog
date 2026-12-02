# -*- coding: utf-8 -*-
"""Frame a screenshot with a furry pink outline and a soft drop shadow.

usage: python3 pink_frame.py in.png out.png [in2.png out2.png ...]
"""
import sys, random, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

PINKS = [(255, 95, 176), (255, 138, 200), (255, 61, 154), (255, 194, 227), (255, 120, 190)]

def frame(src, dst, border=9, radius=22, pad=70, fur=(9, 20), seed=7):
    random.seed(seed)
    im = Image.open(src).convert("RGBA")
    w, h = im.size
    S = 2  # supersample
    W, H = (w + 2 * pad) * S, (h + 2 * pad) * S
    # rounded screenshot
    shot = im.resize((w * S, h * S), Image.LANCZOS)
    m = Image.new("L", shot.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, shot.size[0] - 1, shot.size[1] - 1], radius * S, fill=255)
    shot.putalpha(m)
    # solid pink border shape
    b = border * S
    ox, oy = pad * S, pad * S
    base = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(base)
    bd.rounded_rectangle([ox - b, oy - b, ox + shot.size[0] + b - 1, oy + shot.size[1] + b - 1],
                         (radius + border) * S, fill=PINKS[0] + (255,))
    # outline mask -> normals
    mask = np.array(base.split()[3], dtype=np.float32) / 255.0
    mb = np.array(Image.fromarray((mask * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(4 * S)), dtype=np.float32) / 255.0
    gy, gx = np.gradient(mb)
    edge = (mask > 0.5) & (np.array(Image.fromarray((mask * 255).astype("uint8")).filter(ImageFilter.MinFilter(3)), dtype=np.float32) / 255.0 < 0.5)
    ys, xs = np.nonzero(edge)
    fur_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fur_layer)
    n = len(xs)
    count = int(n * 1.6)
    for _ in range(count):
        i = random.randrange(n)
        x, y = xs[i], ys[i]
        nx, ny = -gx[y, x], -gy[y, x]
        L = math.hypot(nx, ny)
        if L < 1e-6:
            continue
        nx, ny = nx / L, ny / L
        a = random.uniform(-0.6, 0.6)
        ca, sa = math.cos(a), math.sin(a)
        dx, dy = nx * ca - ny * sa, nx * sa + ny * ca
        ln = random.uniform(*fur) * S
        # slight curl
        mx, my = x + dx * ln * 0.55 + random.uniform(-1.5, 1.5) * S, y + dy * ln * 0.55 + random.uniform(-1.5, 1.5) * S
        ex, ey = x + dx * ln, y + dy * ln
        col = random.choice(PINKS) + (random.randint(190, 255),)
        fd.line([(x - dx * 3 * S, y - dy * 3 * S), (mx, my), (ex, ey)], fill=col, width=max(2, int(1.6 * S)))
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(fur_layer)
    out.alpha_composite(base)
    out.alpha_composite(shot, (ox, oy))
    # drop shadow from union of everything
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    alpha = out.split()[3].point(lambda v: int(v * 0.65))
    sh.putalpha(alpha)
    sh = sh.filter(ImageFilter.GaussianBlur(10 * S))
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    canvas.alpha_composite(sh, (6 * S, 12 * S))
    canvas.alpha_composite(out)
    canvas = canvas.resize((W // S, H // S), Image.LANCZOS)
    canvas.save(dst, optimize=True)
    return canvas.size

if __name__ == "__main__":
    a = sys.argv[1:]
    for i in range(0, len(a) - 1, 2):
        print(a[i], "->", a[i + 1], frame(a[i], a[i + 1]))
