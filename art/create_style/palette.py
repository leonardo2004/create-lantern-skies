"""Create-like palettes and the automatic restyle: every colour of a texture is sorted into a material (stone or a metal
accent) and snapped to that material's ramp by its brightness rank, then lone speckles are smoothed away. That gives the
flat, few-tone, clean shading of Create's own textures without copying any of them."""
from PIL import Image

def hexes(*cs):
    return [tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) for c in cs]

# dark -> light
RAMPAS = {
    "cobre": hexes("4a231c", "6e3526", "9a4b33", "c06642", "dc8a5e", "f1b58a"),
    "latao": hexes("4f3218", "7d5426", "b07a36", "d9a64e", "f0cc72", "fbe7a8"),
    "andesito": hexes("3b3d3a", "565a55", "737871", "8f958c", "aab0a6", "c8ccc2"),
    "madeira": hexes("2a1a10", "3e2817", "573a20", "70502d", "8a683b"),
    "seared": hexes("231f1d", "35302c", "48423c", "5c554d", "726a60", "8b8275"),
    "scorched": hexes("21160f", "33231a", "473226", "5c4232", "735440", "8b6a52"),
    "vidro": hexes("1d2a33", "33505c", "5b8594", "9cc4cc", "d8eef0"),
    "lava": hexes("8c2a12", "c4481a", "eb7424", "fba93c", "ffd86a", "fff2b0"),
    "azul_tela": hexes("12303a", "1f5866", "3c8f9c", "7fd0d6", "c6f4f2"),
    "andesito_cr": hexes("2d2f2d", "43463f", "5e635b", "7a8077", "979f93"),  # darker casing, like Create Energistics machines
    "nether": hexes("574f47", "786e62", "988d7d", "b8ad9b", "d6ccb9", "ede5d4"),  # nether quartz: warm cream
    "quartzo": hexes("4d5961", "6d7b85", "8d9ca7", "aebcc5", "ccd8de", "e9f0f3"),  # certus quartz: pale cool stone
    "certus": hexes("34506a", "4e728f", "6f95b4", "94b8d2", "b9d6e8", "e1f0f8"),  # certus quartz: restrained ice blue, still not vanilla quartz
    "certus_carregado": hexes("3a5a78", "5a86a8", "83b2d2", "ade0f0", "d2f4fb", "f4fdff"),  # charged: lighter, a touch cyan
    "fluix": hexes("231a30", "3b2b52", "58427a", "77599f", "9c80c3"),  # fluix and purple glow
}


def lum(c):
    return 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]


def sat_quente(c):
    r, g, b = c[:3]
    mx, mn = max(r, g, b), min(r, g, b)
    return mx - mn > 40 and r >= g >= b - 10 and r > b + 30


def restyle(img, base="seared", acento="cobre", outros=None):
    """outros: extra rules (predicate(rgb) -> ramp name), checked first"""
    img = img.convert("RGBA")
    px = img.load()
    w, h = img.size
    grupos = {}
    for y in range(h):
        for x in range(w):
            c = px[x, y]
            if c[3] == 0:
                continue
            rampa = None
            for pred, nome in (outros or []):
                if pred(c):
                    rampa = nome
                    break
            if rampa is None:
                rampa = acento if sat_quente(c) else base
            grupos.setdefault(rampa, set()).add(c[:3])
    mapa = {}
    for rampa, cores in grupos.items():
        cores = sorted(cores, key=lum)
        tons = RAMPAS[rampa]
        lmin, lmax = lum(cores[0]), lum(cores[-1])
        for c in cores:
            # brightness position inside this group, kept relative so dark accents stay darker
            t = 0.5 if lmax - lmin < 1 else (lum(c) - lmin) / (lmax - lmin)
            mapa[(rampa, c)] = tons[min(len(tons) - 1, int(t * len(tons)))]
    out = Image.new("RGBA", img.size)
    po = out.load()
    for y in range(h):
        for x in range(w):
            c = px[x, y]
            if c[3] == 0:
                continue
            rampa = None
            for pred, nome in (outros or []):
                if pred(c):
                    rampa = nome
                    break
            if rampa is None:
                rampa = acento if sat_quente(c) else base
            po[x, y] = mapa[(rampa, c[:3])] + (c[3],)
    return limpar(out)


def limpar(img):
    """a pixel whose 4 neighbours all share one other colour takes it (no single-pixel noise)"""
    px = img.load()
    w, h = img.size
    copia = img.copy()
    pc = copia.load()
    for y in range(h):
        for x in range(w):
            if pc[x, y][3] == 0:
                continue
            viz = [pc[x + dx, y + dy] for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))
                   if 0 <= x + dx < w and 0 <= y + dy < h and (x + dx) // 16 == x // 16 and (y + dy) // 16 == y // 16]
            if len(viz) == 4 and len(set(viz)) == 1 and viz[0] != pc[x, y] and viz[0][3] == pc[x, y][3] \
                    and abs(lum(viz[0]) - lum(pc[x, y])) < 40:
                px[x, y] = viz[0]
    return img
