#!/usr/bin/env python3
"""Imports the Create Energistics 1.1.2 art (Halex, MIT) into the AE2 pack of lantern-skies-create-style: only the ae2
namespace, with the model references fixed for AE2 19. Textures whose layout AE2 19 changed (art/create_style/ae2_incompatible.json,
written by `ce_import.py --verificar`, needs Pillow) are skipped; ae2.py recolours those from AE2's own files instead.

Run through packs.py."""
import io
import json
import shutil
import sys
import zipfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
DESTINO = RAIZ.parent / "lantern-skies-create-style/packs/ae2"
CE = RAIZ / "art/source/create-energistics-1.1.2-mc1.20.4.zip"



def modelo(dados):
    """namespace-less particle textures ("charged_staff_modified") point at minecraft:, so give them ae2:item/"""
    for k, v in list(dados.get("textures", {}).items()):
        if isinstance(v, str) and ":" not in v and not v.startswith("#"):
            dados["textures"][k] = "ae2:item/" + v
        elif v == "ae2:block/drive/drive_side":  # not in the pack nor in AE2 19: only the particle used it
            dados["textures"][k] = "ae2:block/drive/drive_left_side"
    return dados


AE2 = RAIZ / "thirdparty/appliedenergistics2-19.2.20.jar"
LISTA = AQUI / "ae2_incompatible.json"  # written by `ce_import.py --verificar` (needs Pillow)


def texturas_de_modelos_3d(ae):
    """Textures used by AE2 models that have their own elements (not a flat generated icon)."""
    usadas = set()
    for nome in ae.namelist():
        if nome.startswith("assets/ae2/models/") and nome.endswith(".json"):
            try:
                dados = json.loads(ae.read(nome))
            except ValueError:
                continue
            if "elements" in dados and nome.startswith("assets/ae2/models/item/"):
                for v in dados.get("textures", {}).values():
                    if isinstance(v, str) and v.startswith("ae2:"):
                        usadas.add(f"assets/ae2/textures/{v[4:]}.png")
    return usadas


def incompativeis(ce):
    """CE textures made for an older AE2 whose layout AE2 19 changed (size, transparency mask or animation): they
    would draw broken (cables, charger, inscriber, crafting CPU lights...). Those keep AE2's own texture. Items are
    kept: an item's silhouette may differ freely."""
    from PIL import Image
    fora = set()
    with zipfile.ZipFile(AE2) as ae:
        nomes = set(ae.namelist())
        modelado = texturas_de_modelos_3d(ae)
        for nome in ce.namelist():
            if not nome.startswith("assets/ae2/textures/") or not nome.endswith(".png") or nome not in nomes:
                continue
            # a flat item icon may change silhouette freely; an item drawn by a 3D model (meteorite compass...) samples
            # fixed UV areas of its texture, so it is judged like a block
            item = nome.startswith("assets/ae2/textures/item/") and nome not in modelado
            a = Image.open(io.BytesIO(ae.read(nome))).convert("RGBA")
            c = Image.open(io.BytesIO(ce.read(nome))).convert("RGBA")
            if a.size != c.size:
                fora.add(nome)
                continue
            if item:
                continue
            diferentes = sum((p[3] > 0) != (q[3] > 0) for p, q in zip(a.getdata(), c.getdata()))
            animacao = (nome + ".mcmeta" in nomes) != (nome + ".mcmeta" in ce.namelist())
            if diferentes > a.size[0] * a.size[1] * 0.08 or animacao:
                fora.add(nome)
        fora |= {n for n in ce.namelist() if n.startswith("assets/ae2/textures/guis/")}
    return fora


def usa(modelo, fora):
    for v in modelo.get("textures", {}).values():
        if isinstance(v, str) and ":" in v:
            ns, p = v.split(":", 1)
            if f"assets/{ns}/textures/{p}.png" in fora:
                return True
    return False


def main():
    for sub in ("models", "blockstates"):  # textures are wiped by ae2.py, which must run first
        shutil.rmtree(DESTINO / "assets/ae2" / sub, ignore_errors=True)
    n = 0
    with zipfile.ZipFile(CE) as z:
        if "--verificar" in sys.argv or not LISTA.exists():
            LISTA.write_text(json.dumps(sorted(incompativeis(z)), indent=1))
        fora = set(json.loads(LISTA.read_text()))
        import ae2  # blocks whose faces would mix Create Energistics art with our recolour are recoloured whole
        with zipfile.ZipFile(AE2) as ae:
            fora |= ae2.misturados(ae, z, fora)
        for nome in z.namelist():
            if not nome.startswith("assets/ae2/") or nome.endswith("/"):
                continue
            if nome in fora or (nome.endswith(".mcmeta") and nome[:-7] in fora):
                continue
            if nome.endswith(".json") and "/models/" in nome and usa(modelo(json.loads(z.read(nome))), fora):
                print("  model left to AE2:", nome)
                continue
            alvo = DESTINO / nome
            alvo.parent.mkdir(parents=True, exist_ok=True)
            if nome.endswith(".json") and "/models/" in nome:
                alvo.write_text(json.dumps(modelo(json.loads(z.read(nome))), indent=1))
            else:
                alvo.write_bytes(z.read(nome))
            n += 1
    print(f"ce_import: {n} files from Create Energistics ({len(fora)} left to AE2 19)")


if __name__ == "__main__":
    main()
