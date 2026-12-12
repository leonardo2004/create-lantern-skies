"""The main menu background: a quiet starry night, as named layers. Nine of the stars carry the nine lights."""
import math, random
from PIL import Image, ImageChops, ImageDraw, ImageFilter
from palette import SPECTRUM
from helpers import mix, clamp, noise01

W, H = 1920, 1080


def gradient():
    img = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(img)
    stops = [(0.0, (4, 6, 16)), (0.55, (9, 14, 32)), (1.0, (17, 27, 54))]
    for y in range(H):
        t = y / (H - 1)
        for (a, ca), (b, cb) in zip(stops, stops[1:]):
            if a <= t <= b:
                col = mix(ca, cb, (t - a) / (b - a))
        d.line([(0, y), (W, y)], fill=clamp(col) + (255,))
    # one step of dither keeps the dark gradient free of bands
    rnd = random.Random(3)
    px = img.load()
    for y in range(H):
        for x in range(W):
            n = rnd.choice((-1, 0, 0, 1))
            r, g, b, a = px[x, y]
            px[x, y] = (max(0, r + n), max(0, g + n), max(0, b + n), a)
    return img


def smooth_noise(x, y, cell, seed):
    gx, gy = x / cell, y / cell
    ix, iy = int(math.floor(gx)), int(math.floor(gy))
    fx, fy = gx - ix, gy - iy
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    a0, a1, b0, b1 = (noise01(ix + i, iy + j, seed) for j in (0, 1) for i in (0, 1))
    a, b = a0 + (a1 - a0) * fx, b0 + (b1 - b0) * fx
    return a + (b - a) * fy


def band_strength(x, y):
    """Distance falloff from a diagonal across the sky."""
    ax, ay, bx, by = -150, 860, 2070, 90
    d = abs((by - ay) * x - (bx - ax) * y + bx * ay - by * ax) / math.hypot(by - ay, bx - ax)
    return math.exp(-(d / 190) ** 2)


def milky_way():
    """A very faint band of dust, computed at quarter size and smoothed."""
    s = 4
    img = Image.new("RGBA", (W // s, H // s), (0, 0, 0, 0))
    px = img.load()
    for j in range(H // s):
        for i in range(W // s):
            x, y = i * s, j * s
            cloud = 0.62 * smooth_noise(x, y, 150, 21) + 0.38 * smooth_noise(x, y, 55, 22)
            k = band_strength(x, y) * max(0.0, cloud - 0.30) * 1.55
            tone = mix((92, 108, 190), (150, 118, 196), smooth_noise(x, y, 300, 23))
            px[i, j] = clamp(tone) + (int(min(1.0, k) * 62),)
    return img.resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(3))


def square(d, x, y, size, colour, alpha):
    d.rectangle([x, y, x + size - 1, y + size - 1], fill=colour + (alpha,))


def star_colour(rnd):
    return rnd.choice([(226, 236, 255)] * 6 + [(176, 204, 255)] * 2 + [(255, 232, 196)])


def faint_stars():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    rnd = random.Random(11)
    placed = 0
    while placed < 1500:
        x, y = rnd.randrange(W), rnd.randrange(H)
        if rnd.random() > 0.38 + 0.62 * band_strength(x, y):  # denser along the band
            continue
        square(d, x, y, 1 if rnd.random() < 0.7 else 2, star_colour(rnd), rnd.randrange(40, 130))
        placed += 1
    return img


def bright_stars():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    rnd = random.Random(29)
    for i in range(150):
        x, y = rnd.randrange(W), int(rnd.random() ** 1.15 * H)
        colour, alpha = star_colour(rnd), rnd.randrange(150, 245)
        size = 3 if i < 34 else 2
        square(d, x, y, size, colour, alpha)
        if i < 12:  # a few with a pixel glint
            for step, fade in ((1, 0.55), (2, 0.28)):
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    square(d, x + dx * step * 3, y + dy * step * 3, 3, colour, int(alpha * fade))
    return img


# where the nine lights shine (screen fractions): a loose arc that stays clear of the logo and buttons
LIGHTS = [(0.055, 0.60), (0.095, 0.37), (0.165, 0.19), (0.285, 0.075), (0.50, 0.045), (0.715, 0.08),
          (0.835, 0.19), (0.905, 0.37), (0.945, 0.60)]


def nine_lights():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d, g = ImageDraw.Draw(img), ImageDraw.Draw(glow)
    for (fx, fy), (_, rgb) in zip(LIGHTS, SPECTRUM):
        x, y = int(fx * W), int(fy * H)
        g.ellipse([x - 13, y - 13, x + 15, y + 15], fill=rgb + (150,))
        core = clamp(mix(rgb, (255, 255, 255), 0.55))
        square(d, x - 1, y - 1, 4, core, 255)
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            square(d, x - 1 + dx * 4, y - 1 + dy * 4, 4, rgb, 150)
    out = glow.filter(ImageFilter.GaussianBlur(11))
    out.alpha_composite(img)
    return out


def layers():
    """[(name, image)] from the bottom up."""
    return [("Night gradient", gradient()), ("Milky way", milky_way()), ("Faint stars", faint_stars()),
            ("Bright stars", bright_stars()), ("Nine lights", nine_lights())]


def build():
    stack = layers()
    final = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    for _, img in stack:
        final.alpha_composite(img)
    return stack, final


if __name__ == "__main__":
    import sys
    build()[1].convert("RGB").save(sys.argv[1], optimize=True)
