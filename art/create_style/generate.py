#!/usr/bin/env python3
"""Lantern Skies Create-style textures for Tinkers (Modern Foundry) and Oritech -> lantern-skies-create-style/packs/{tinkers,oritech}/assets/...
(create_style.py in core/ puts them in the Core's built-in pack).

Tinkers smeltery and foundry: the central pieces are redrawn (drawing.compose: Create-like bricks or panels, copper on
the smeltery, brass on the foundry, the original alpha kept); everything else gets the palette restyle.
Oritech machines: Oritech's own recolouring scheme (the exact orange and blue it ships for its colour variants), mapped
to Create's brass (copper for the heat machines) and dark wood, with the slate greys moved to Create's andesite.

    python3 generate.py   (needs Pillow)"""
import io
import json
import shutil
import sys
import zipfile
from pathlib import Path
from PIL import Image

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(RAIZ / "tools"))
import pack  # noqa: E402
from palette import RAMPAS, restyle, lum  # noqa: E402
from drawing import compor, e_vidro, e_lava, e_roxo  # noqa: E402

PACKS = AQUI.parent.parent.parent / "lantern-skies-create-style/packs"

# ---------------------------------------------------------------- Tinkers
FUNDO = {  # texture (without .png) -> background of the redraw
    "seared/bricks": "tijolos", "seared/cracked_bricks": "rachados", "seared/small_bricks": "tijolos_pequenos",
    "scorched/bricks": "tijolos",
    "controller/smeltery_unformed": "tijolos", "controller/smeltery_inactive": "tijolos", "controller/smeltery_active": "tijolos",
    "controller/foundry_unformed": "tijolos", "controller/foundry_inactive": "tijolos", "controller/foundry_active": "tijolos",
    "controller/melter_side": "painel", "controller/melter_inactive": "painel", "controller/melter_active": "painel",
    "controller/heater_inactive": "painel", "controller/heater_active": "painel",
    "controller/alloyer_side": "painel", "controller/alloyer_inactive": "painel", "controller/alloyer_active": "painel",
    "io/drain_front_inactive": "tijolos", "io/drain_front_active": "tijolos", "io/duct_front_inactive": "tijolos",
    "io/duct_front_active": "tijolos", "io/back": "tijolos",
    "tank/fuel_tank": "painel", "tank/ingot_tank": "painel", "tank/fuel_gauge": "painel", "tank/ingot_gauge": "painel",
    "tank/tank_top": "painel", "tank/gauge_top": "painel", "tank/casting_tank": "painel", "tank/casting_tank_top": "painel",
    "casting/table_top": "painel", "casting/table_side": "painel", "casting/table_bottom": "painel",
    "casting/basin_top": "painel", "casting/basin_side": "painel", "casting/basin_bottom": "painel",
    "casting/table_plate": "painel", "casting/tank_side": "painel", "casting/tank_top": "painel",
    "faucet": "painel", "channel_in": "painel", "channel_out": "painel",
}


def tinkers(saida):
    jar = next((RAIZ / "dist/mods").glob("TinkersConstruct-*.jar"))
    n = 0
    with zipfile.ZipFile(jar) as z:
        for nome in z.namelist():
            pre = "assets/modernfoundry/textures/block/"
            if not nome.startswith(pre) or not nome.endswith(".png"):
                continue
            rel = nome[len(pre):]
            if not rel.startswith(("smeltery/", "foundry/")):
                continue
            scorched = rel.startswith("foundry/")
            pedra, metal = ("scorched", "latao") if scorched else ("seared", "cobre")
            chave = rel.split("/", 1)[1][:-4]
            ativo = chave.endswith("_active") or "lamp" in chave  # only lit textures show molten/fire colours
            img = Image.open(io.BytesIO(z.read(nome))).convert("RGBA")
            w, h = img.size
            out = Image.new("RGBA", img.size)
            for f in range(h // w if w else 1):  # animated textures: every frame the same way
                quadro = img.crop((0, f * w, w, (f + 1) * w))
                if chave in FUNDO and w == 16:
                    novo = compor(quadro, FUNDO[chave], pedra, metal, ativo)
                else:
                    novo = compor(quadro, "nenhum", pedra, metal, ativo)
                out.paste(novo, (0, f * w))
            alvo = saida / nome
            alvo.parent.mkdir(parents=True, exist_ok=True)
            out.save(alvo)
            if nome + ".mcmeta" in z.namelist():  # keep the animation in the same pack as the frames
                (saida / (nome + ".mcmeta")).write_bytes(z.read(nome + ".mcmeta"))
            n += 1
    return n


# ---------------------------------------------------------------- Oritech
def h(*cs):
    return [tuple(int(c.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)) for c in cs]

# Oritech's source colours (generate_colors.sh in its jar): primary orange, blue accents, tech door
ORIGEM_PRIMARIA = h("#c36c2b", "#b25020", "#9c3215", "#921507", "#d18b33", "#ae6531", "#9b4c28", "#8f391a", "#b38040", "#7c2e13")
ORIGEM_ACENTO = h("#252f64", "#1b1b4b", "#2b4178", "#2d4c81")
ORIGEM_PORTA = h("#842a3f", "#c6544c", "#e87f4a", "#f5ad69", "#ffdc89")
# same order: main, dark, darker, darkest, highlight, mid, mid-dark, shadow, muted, deep shadow
LATAO = h("#d9a64e", "#b07a36", "#8a5e28", "#5c3a17", "#f0cc72", "#c8923f", "#a06f30", "#7d5426", "#bf9a5a", "#4f3218")
COBRE = h("#c06642", "#9a4b33", "#7a3b28", "#5a2a1f", "#dc8a5e", "#b05c3c", "#8f4730", "#6e3526", "#b07a5e", "#4a231c")
MADEIRA = h("#573a20", "#3e2817", "#70502d", "#8a683b")
PORTA = h("#5c3a17", "#8a5e28", "#c8923f", "#f0cc72", "#fbe7a8")
CALOR = {"foundry_block", "powered_furnace_block", "lava_generator_block", "steam_engine_block", "fuel_generator_block",
         "basic_generator_block", "atomic_forge_block", "bio_generator_block"}


def cinza_azulado(c):
    r, g, b = c[:3]
    return max(r, g, b) - min(r, g, b) < 45 and b >= r - 4 and 12 < lum(c) < 185  # very light = glass, kept


def oritech_img(img, quente):
    img = img.convert("RGBA")
    mapa = dict(zip(ORIGEM_PRIMARIA, COBRE if quente else LATAO))
    mapa.update(zip(ORIGEM_ACENTO, MADEIRA))
    mapa.update(zip(ORIGEM_PORTA, PORTA))
    px = img.load()
    ands = RAMPAS["andesito"]
    cinzas = sorted({px[x, y][:3] for y in range(img.size[1]) for x in range(img.size[0])
                     if px[x, y][3] and px[x, y][:3] not in mapa and cinza_azulado(px[x, y])}, key=lum)
    if cinzas:
        lo, hi = lum(cinzas[0]), lum(cinzas[-1])
        for c in cinzas:
            t = 0.5 if hi - lo < 1 else (lum(c) - lo) / (hi - lo)
            mapa[c] = ands[min(len(ands) - 1, int(t * len(ands)))]
    trocados = 0
    for y in range(img.size[1]):
        for x in range(img.size[0]):
            c = px[x, y]
            if c[3] and c[:3] in mapa:
                px[x, y] = mapa[c[:3]] + (c[3],)
                trocados += 1
    return img, trocados


def oritech(saida):
    jar = next((pack.SOURCE / "mods").glob("oritech-neoforge-*.jar"))
    n = 0
    with zipfile.ZipFile(jar) as z:
        nomes = set(z.namelist())
        for nome in sorted(nomes):
            pre = "assets/oritech/textures/block/"
            if not nome.startswith(pre) or not nome.endswith(".png") or "/colored/" in nome or "glowmask" in nome:
                continue
            rel = nome[len(pre):]
            if rel.startswith(("fluid/", "industrial_glass")) or "_ore" in rel or "resource_node" in rel or "crop" in rel:
                continue
            img = Image.open(io.BytesIO(z.read(nome))).convert("RGBA")
            # only textures that carry Oritech's machine colours (machines, addons, frames, pipes, plating)
            cores = [c for c in img.getdata() if c[3]]
            if not cores:
                continue
            maquina = sum(1 for c in cores if c[:3] in ORIGEM_PRIMARIA or c[:3] in ORIGEM_ACENTO or c[:3] in ORIGEM_PORTA)
            if maquina / len(cores) < 0.02 and not rel.startswith(("machine_", "models/")):
                continue
            novo, _ = oritech_img(img, Path(rel).stem in CALOR)
            alvo = saida / nome
            alvo.parent.mkdir(parents=True, exist_ok=True)
            novo.save(alvo)
            if nome + ".mcmeta" in nomes:
                (saida / (nome + ".mcmeta")).write_bytes(z.read(nome + ".mcmeta"))
            n += 1
        n += variantes(z, nomes, saida)
    return n


# ColorableMachine.getDefaultColor() overrides in Oritech 1.3.3: these never show the base texture unpainted
PADRAO_COLORIDO = {"refinery_block_fluxite", "refinery_module_block_fluxite", "unstable_container_camo"}


def suave(c, guia):
    """a skin colour in Create's manner: hue kept, saturation cut, pulled a little toward the default skin's tone"""
    import colorsys
    h, l, s = colorsys.rgb_to_hls(*(v / 255 for v in c[:3]))
    r, g, b = colorsys.hls_to_rgb(h, l, s * 0.55)
    return tuple(round(v * 255 * 0.8 + w * 0.2) for v, w in zip((r, g, b), guia))


def variantes(z, nomes, saida):
    """The colour skins of a machine (models/colored/<machine>_<skin>.png: camo, fluxite, netherite...): each pixel
    the default skin paints with Oritech's main colour gets the skin's own colour, softened; the rest is the
    restyled default texture, so every skin shares the Create look."""
    pre = "assets/oritech/textures/block/models/"
    n = 0
    for nome in sorted(nomes):
        if not nome.startswith(pre + "colored/") or not nome.endswith(".png"):
            continue
        arquivo = nome.rsplit("/", 1)[1][:-4]
        base = next((b for b in sorted(nomes, key=len, reverse=True)
                     if b.startswith(pre) and "/colored/" not in b and b.endswith(".png")
                     and arquivo.startswith(b[len(pre):-4] + "_")), None)
        if base is None or not (saida / base).exists():
            continue
        orig = Image.open(io.BytesIO(z.read(base))).convert("RGBA")
        pele = Image.open(io.BytesIO(z.read(nome))).convert("RGBA")
        feito = Image.open(saida / base).convert("RGBA")
        if orig.size != pele.size:
            continue
        po, pp, pf = orig.load(), pele.load(), feito.load()
        out = Image.new("RGBA", pele.size)
        pt = out.load()
        for y in range(pele.size[1]):
            for x in range(pele.size[0]):
                o, v, f = po[x, y], pp[x, y], pf[x, y]
                if o[:3] in ORIGEM_PRIMARIA or (o[:3] != v[:3] and v[3]):
                    pt[x, y] = suave(v, f[:3]) + (v[3],)
                else:  # the skin's own transparency always wins
                    pt[x, y] = (f[:3] if f[3] else v[:3]) + (v[3],)
        if arquivo in PADRAO_COLORIDO:  # this skin is what the machine wears unpainted: give it the Create look
            out = Image.new("RGBA", pele.size)
            out.putdata([(f[:3] if f[3] else v[:3]) + (v[3],) for f, v in zip(feito.getdata(), pele.getdata())])
        alvo = saida / nome
        alvo.parent.mkdir(parents=True, exist_ok=True)
        out.save(alvo)
        n += 1
    return n


def main():
    for pack, ns in (("tinkers", "modernfoundry"), ("oritech", "oritech")):
        shutil.rmtree(PACKS / pack / "assets" / ns, ignore_errors=True)
    print(f"create style: {tinkers(PACKS / 'tinkers')} Tinkers textures, {oritech(PACKS / 'oritech')} Oritech textures -> {PACKS}")


if __name__ == "__main__":
    main()
