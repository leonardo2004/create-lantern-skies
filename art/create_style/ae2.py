#!/usr/bin/env python3
"""Create-style recolour of the Applied Energistics 2 textures that Create Energistics does not cover (or covers with a
layout AE2 19 no longer has) -> ../lantern-skies-ae2-style/assets/ae2/textures/... (its own resource pack, not bundled in the Core).

Same engine as the Tinkers/Oritech pass (palette.restyle): every colour is sorted into a material and snapped to that
material's ramp by brightness, so layouts, UV atlases and animations stay exactly as AE2 draws them. Left untouched on
purpose: status lights and colour masks (their colour means something), the colour-coded cables, GUIs and debug items.

    python3 ae2.py [--sheet FILE]      (needs Pillow; run in the modpack repo, the Core build then picks the files up)"""
import colorsys
import io
import json
import re
import sys
import zipfile
from pathlib import Path

from PIL import Image

import palette
from palette import restyle, sat_quente

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
AE2 = RAIZ / "thirdparty/appliedenergistics2-19.2.20.jar"
CE = RAIZ / "art/source/create-energistics-1.1.2-mc1.20.4.zip"
LISTA = AQUI / "ae2_incompatible.json"
SAIDA = RAIZ.parent / "lantern-skies-create-style/packs/ae2"  # AE2 art is CC BY-NC-SA, so it lives in its own pack, never in the MIT Core
PRE = "assets/ae2/textures/"

MANTER = re.compile(r"(/guis?/|/patchouli/|/particle/|/entity/|/debug/|/unused/|/part/cable/|light|_led|glow|channels|color|tint|mask"
                    r"|status|frequency|p2p_tunnel|drive_cells|ender_dust|part/.*_(bright|dark|medium|bri|dar|med)\b)")
FERRAMENTA = re.compile(r"(axe|hoe|shovel|sword|wrench|knife|staff)")


def hsv(c):
    h, s, v = colorsys.rgb_to_hsv(c[0] / 255, c[1] / 255, c[2] / 255)
    return h * 360, s, v


def azul(c):
    h, s, v = hsv(c)
    return 175 <= h < 250 and s > 0.25 and v > 0.35


def roxo(c):
    h, s, v = hsv(c)
    return (250 <= h < 340 or h < 12) and s > 0.28 and v > 0.2 and not sat_quente(c)


def familia(nome):
    p = nome[len(PRE):]
    if "sky_stone" in p or "sky_dust" in p or "meteor" in p or "sky_compass" in p:
        return "ceu"
    if "fluix" in p:
        return "fluix"
    if re.search(r"quartz|certus|budding|_bud|cluster|fixture|glass|charged", p):
        return "quartzo"
    return "maquina"


def estilo(nome):
    """-> kwargs for palette.restyle"""
    fam, p = familia(nome), nome[len(PRE):]
    if fam == "ceu":
        return dict(base="seared", acento="latao")
    if fam == "fluix":
        return dict(base="fluix", acento="latao")
    if fam == "quartzo":
        acento = "madeira" if p.startswith("item/") and FERRAMENTA.search(p) else "latao"
        base = "nether" if "nether" in p else ("certus_carregado" if "charged" in p else "certus")
        return dict(base=base, acento=acento)
    return dict(base="andesito_cr", acento="latao", outros=[(azul, "azul_tela"), (roxo, "fluix")])


def modelo_json(nome, ae, ce):
    """the model AE2 will actually use here: Create Energistics' when it ships one, else AE2's own"""
    for z in (ce, ae):
        if nome in z.namelist():
            try:
                return json.loads(z.read(nome))
            except ValueError:
                return {}
    return {}


def texturas_do_modelo(ref, ae, ce, fundo=0):
    """every ae2 texture a model reaches through its parent chain"""
    if fundo > 6 or not ref.startswith("ae2:"):
        return set()
    dados = modelo_json(f"assets/ae2/models/{ref[4:]}.json", ae, ce)
    achadas = {f"{PRE}{v[4:]}.png" for v in dados.get("textures", {}).values() if isinstance(v, str) and v.startswith("ae2:")}
    achadas |= texturas_do_modelo(dados.get("parent", ""), ae, ce, fundo + 1)
    return achadas


def misturados(ae, ce, inc):
    """Create Energistics textures that share a block with a texture we recolour ourselves. Faces of one block must come from
    one source, or the top and the sides read as two different materials; those CE textures are recoloured from AE2's own
    art instead. Blocks are linked through shared textures, so a whole family converts together."""
    a = {n for n in ae.namelist() if n.startswith(PRE) and n.endswith(".png")}
    c = {n for n in ce.namelist() if n.startswith(PRE) and n.endswith(".png")}
    do_ce = (a & c) - inc
    nossas = {n for n in a if n not in do_ce and not MANTER.search(n)}
    pai = {}

    def raiz(x):
        while pai.setdefault(x, x) != x:
            pai[x] = pai[pai[x]]
            x = pai[x]
        return x

    for nome in ae.namelist():
        if not (nome.startswith("assets/ae2/blockstates/") and nome.endswith(".json")):
            continue
        dados = modelo_json(nome, ae, ce)
        refs = set()

        def varrer(o):
            if isinstance(o, dict):
                if isinstance(o.get("model"), str):
                    refs.add(o["model"])
                for v in o.values():
                    varrer(v)
            elif isinstance(o, list):
                for v in o:
                    varrer(v)

        varrer(dados)
        tex = set()
        for r in refs:
            tex |= texturas_do_modelo(r, ae, ce)
        tex = {t for t in tex if t in do_ce or t in nossas}
        for t in tex:
            pai[raiz(t)] = raiz(next(iter(tex)))
    grupos = {}
    for t in list(pai):
        grupos.setdefault(raiz(t), set()).add(t)
    converter = set()
    for g in grupos.values():
        if g & do_ce and g & nossas:
            converter |= g & do_ce
    return converter


def alvos(ae, ce):
    inc = set(json.loads(LISTA.read_text()))
    inc |= misturados(ae, ce, inc)
    a = {n for n in ae.namelist() if n.startswith(PRE) and n.endswith(".png")}
    c = {n for n in ce.namelist() if n.startswith(PRE) and n.endswith(".png")}
    return sorted(n for n in (a - ((a & c) - inc)) if not MANTER.search(n))


def manter_saturadas(antes, depois, limite=0.55):
    """item cells/cards keep their tier colours: only the greys and warm metals are restyled"""
    pa, pd = antes.load(), depois.load()
    for y in range(antes.height):
        for x in range(antes.width):
            c = pa[x, y]
            if c[3] and hsv(c)[1] > limite and hsv(c)[2] > 0.5 and not sat_quente(c):
                pd[x, y] = c
    return depois


def main():
    sheet = sys.argv[sys.argv.index("--sheet") + 1] if "--sheet" in sys.argv else None
    ae, ce = zipfile.ZipFile(AE2), zipfile.ZipFile(CE)
    alvo_dir = SAIDA / "assets/ae2/textures"
    for velho in alvo_dir.rglob("*") if alvo_dir.exists() else []:
        if velho.is_file():
            velho.unlink()
    feitos = []
    for nome in alvos(ae, ce):
        img = Image.open(io.BytesIO(ae.read(nome))).convert("RGBA")
        novo = restyle(img, **estilo(nome))
        if nome.startswith(PRE + "item/") and familia(nome) == "maquina":
            novo = manter_saturadas(img, novo)
        destino = SAIDA / nome
        destino.parent.mkdir(parents=True, exist_ok=True)
        novo.save(destino)
        if nome + ".mcmeta" in ae.namelist():  # the animation must live in the same pack as its frames
            (SAIDA / (nome + ".mcmeta")).write_bytes(ae.read(nome + ".mcmeta"))
        feitos.append((nome, img, novo))
    print(f"ae2: {len(feitos)} textures restyled")
    if sheet:
        contact(feitos, sheet)


def contact(feitos, arquivo):
    from PIL import ImageDraw
    S, cols = 4, 8
    W = 16 * S
    linhas = (len(feitos) + cols - 1) // cols
    folha = Image.new("RGB", (cols * (2 * W + 26), linhas * (W + 18)), (30, 34, 44))
    d = ImageDraw.Draw(folha)
    for k, (nome, a, b) in enumerate(feitos):
        x, y = (k % cols) * (2 * W + 26), (k // cols) * (W + 18)
        for j, im in enumerate((a, b)):
            if im.height > im.width:
                im = im.crop((0, 0, im.width, im.width))
            im = im.resize((W, W), Image.NEAREST)
            fundo = Image.new("RGBA", im.size, (60, 60, 70, 255))
            fundo.alpha_composite(im)
            folha.paste(fundo.convert("RGB"), (x + j * (W + 4), y + 14))
        d.text((x, y + 1), nome[len(PRE):][:26], fill=(190, 195, 205))
    folha.save(arquivo)


if __name__ == "__main__":
    main()
