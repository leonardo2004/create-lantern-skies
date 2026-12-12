"""Create-style smeltery/foundry pieces with the detail of the originals kept.

Each texture keeps the original's alpha mask and every pixel's place; colours move onto fine Create-like ramps (about
ten tones, so the grain, chips and gradients of the original stay), and Create's own marks go on top: a strong
highlight under each mortar line and a shadow above it, a bevelled casing frame on panels, and metal fittings with an
edge bevel, corner rivets and a dark outline where they meet the stone."""
from PIL import Image
from palette import RAMPAS, lum, sat_quente


def fina(nome, n=10):
    """the ramp interpolated to n tones"""
    r = RAMPAS[nome]
    out = []
    for i in range(n):
        t = i / (n - 1) * (len(r) - 1)
        a, b = r[int(t)], r[min(len(r) - 1, int(t) + 1)]
        f = t - int(t)
        out.append(tuple(round(a[k] + (b[k] - a[k]) * f) for k in range(3)))
    return out


def e_vidro(c):
    r, g, b = c[:3]
    return b > r + 15 and b >= g and lum(c) < 140 or (abs(r - g) < 12 and abs(g - b) < 20 and lum(c) < 70 and b > r)


def e_roxo(c):
    """the foundry's obsidian-purple fittings, down to their near-black shades"""
    r, g, b = c[:3]
    return b > g + 10 and b > r + 8 and r >= g


def e_lava(c):
    r, g, b = c[:3]
    return r > 200 and g > 90 and b < 90 and r - b > 150


def tipo_de(c, lava=False):
    if c[3] == 0:
        return None
    if lava and (e_lava(c) or lum(c) > 170):
        return "lava"
    if sat_quente(c) or e_roxo(c) or lum(c) > 185 and c[0] > c[2] + 10:
        return "metal"
    if lum(c) > 170 and c[2] >= c[0]:
        return "vidro"   # glints on glass
    if lum(c) < 18:
        return "escuro"
    if e_vidro(c):
        return "vidro"
    return "pedra"


def remapear(pxs, rampa, contraste=1.0):
    """{pos: colour} -> {pos: index into the fine ramp}, by brightness between the 4th and 96th percentile"""
    if not pxs:
        return {}
    ls = sorted(lum(c) for c in pxs.values())
    lo, hi = ls[int(len(ls) * 0.04)], ls[int(len(ls) * 0.96) - 1 if len(ls) > 1 else 0]
    n = len(rampa)
    out = {}
    for p, c in pxs.items():
        t = 0.5 if hi - lo < 1 else (lum(c) - lo) / (hi - lo)
        t = 0.5 + (t - 0.5) * contraste
        out[p] = max(0, min(n - 1, round(t * (n - 1))))
    return out


def compor(original, fundo="tijolos", pedra="seared", metal="cobre", lava=False):
    orig = original.convert("RGBA")
    po = orig.load()
    w, h = orig.size
    tipos = {(x, y): tipo_de(po[x, y], lava) for y in range(h) for x in range(w)}
    rp, rm, rv, rl = fina(pedra), fina(metal), fina("vidro", 8), fina("lava", 8)
    grupos = {t: {p: po[p] for p, tt in tipos.items() if tt == t} for t in ("pedra", "metal", "vidro", "lava")}
    ip = remapear(grupos["pedra"], rp, 1.1)
    im = remapear(grupos["metal"], rm, 0.85)
    iv = remapear(grupos["vidro"], rv)
    il = remapear(grupos["lava"], rl)
    n = len(rp)

    # Create's brick bevel: mortar = darkest stone; under/left of it a highlight, above/right of it a shadow
    argamassa = {p for p, i in ip.items() if i <= 1}
    if fundo in ("tijolos", "rachados", "tijolos_pequenos"):
        for (x, y), i in list(ip.items()):
            if (x, y) in argamassa:
                ip[x, y] = 0
                continue
            if (x, y - 1) in argamassa or y == 0 and (x, h - 1) in argamassa:
                ip[x, y] = min(n - 1, max(i, n - 4) + 2)
            elif (x - 1, y) in argamassa:
                ip[x, y] = min(n - 1, i + 2)
            elif (x, y + 1) in argamassa:
                ip[x, y] = max(1, i - 2)
            elif (x + 1, y) in argamassa:
                ip[x, y] = max(1, i - 1)
    elif fundo == "painel":
        # casing frame: 1px light top/left, dark bottom/right, a darker groove one pixel in
        for (x, y), i in list(ip.items()):
            if y == 0 or x == 0:
                ip[x, y] = n - 1 if y == 0 else n - 2
            elif y == h - 1 or x == w - 1:
                ip[x, y] = 0
            elif y == h - 2 or x == w - 2:
                ip[x, y] = max(1, min(i, 3))
            elif y == 1 or x == 1:
                ip[x, y] = min(n - 2, max(i, n - 4))

    # metal: bevel on each part's edges, rivets on the corners of big plates
    def m(x, y):
        return tipos.get((x, y)) == "metal"
    nm = len(rm)
    for (x, y), i in list(im.items()):
        if not m(x, y - 1):
            im[x, y] = min(nm - 1, i + 2)
        elif not m(x - 1, y):
            im[x, y] = min(nm - 1, i + 1)
        elif not m(x, y + 1) or not m(x + 1, y):
            im[x, y] = max(0, i - 2)
    vistos = set()
    for p in grupos["metal"]:
        if p in vistos:
            continue
        pilha, regiao = [p], []
        vistos.add(p)
        while pilha:
            q = pilha.pop()
            regiao.append(q)
            for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                r = (q[0] + d[0], q[1] + d[1])
                if r not in vistos and m(*r):
                    vistos.add(r)
                    pilha.append(r)
        xs, ys = [q[0] for q in regiao], [q[1] for q in regiao]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        if x1 - x0 >= 5 and y1 - y0 >= 4 and len(regiao) >= 24:
            for rx, ry in ((x0 + 1, y0 + 1), (x1 - 1, y0 + 1), (x0 + 1, y1 - 1), (x1 - 1, y1 - 1)):
                if m(rx, ry) and m(rx + 1, ry + 1):
                    im[rx, ry] = nm - 1
                    im[rx + 1, ry + 1] = 1

    out = Image.new("RGBA", (w, h))
    pt = out.load()
    for (x, y), t in tipos.items():
        if t is None:
            continue
        a = po[x, y][3]
        if t == "pedra":
            c = rp[ip[x, y]]
            if any(tipos.get((x + dx, y + dy)) == "metal" for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1))):
                c = rp[0]  # dark outline around metal fittings, as Create draws its parts
        elif t == "metal":
            c = rm[im[x, y]]
        elif t == "vidro":
            c = rv[iv[x, y]]
        elif t == "lava":
            c = rl[il[x, y]]
        else:
            c = (14, 12, 11)
        pt[x, y] = c + (a,)
    return out
