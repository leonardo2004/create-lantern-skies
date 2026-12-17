#!/usr/bin/env python3
"""Writes en/40_Materials.txt: the Tinkers material rankings, from tinkers_materials.json.

tinkers_materials.json is what a dedicated server running the pack reports (Modern Foundry's material registry after
every data pack, so materials whose ingredient no mod adds are left out, and our extra metals are in). To refresh it,
export it again from a server with the pack and run this script; generate.py only reads the text it writes."""
import glob, json, re, zipfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
MATERIAIS = [m for m in json.loads((AQUI / "tinkers_materials.json").read_text()) if m["items"] > 0]
# items Almost Unified hides in favour of another mod's (pack/extra-config/almostunified): the quest shows the one players get
UNIFICADO = {"createnuclear:steel_ingot": "tfmg:steel_ingot", "createbigcannons:cast_iron_ingot": "tfmg:cast_iron_ingot"}
for _m in MATERIAIS:
    _m["first_item"] = UNIFICADO.get(_m["first_item"], _m["first_item"])
LANG = json.loads(zipfile.ZipFile(glob.glob(str(RAIZ / "dist/mods/TinkersConstruct-*.jar"))[0]).read("assets/modernfoundry/lang/en_us.json"))
LANG.update(json.loads(zipfile.ZipFile(glob.glob(str(RAIZ / "dist/mods/lantern-skies-core-*.jar"))[0]).read("assets/modernfoundry/lang/en_us.json")))
TIER = {"WOOD": 0, "GOLD": 1, "STONE": 2, "IRON": 3, "DIAMOND": 4, "NETHERITE": 5}
TIER_NOME = {"WOOD": "wood", "GOLD": "gold", "STONE": "stone", "IRON": "iron", "DIAMOND": "diamond", "NETHERITE": "netherite"}


def nome(m):
    return LANG["material.modernfoundry." + m["id"].split(":")[1]]


def stats(m, tipo):
    """every stat block of a kind, as dicts of numbers (tier kept as text)"""
    blocos = []
    for s in m["stats"]:
        if s.startswith(tipo):
            d = {}
            for k, v in re.findall(r"(\w+)=([^,\]]+)", s):
                try:
                    d[k] = float(v)
                except ValueError:
                    d[k] = v
            blocos.append(d)
    return blocos


def num(x):
    return f"{x:g}"


def pct(x):
    return f"{x * 100:+.0f}%"


cabecas = [(m, stats(m, "HeadMaterialStats")[0]) for m in MATERIAIS if stats(m, "HeadMaterialStats")]
cabos = [(m, stats(m, "HandleMaterialStats")[0]) for m in MATERIAIS if stats(m, "HandleMaterialStats")]
arcos = [(m, stats(m, "LimbMaterialStats")[0]) for m in MATERIAIS if stats(m, "LimbMaterialStats")]
placas = []
for m in MATERIAIS:
    p = stats(m, "PlatingMaterialStats")
    if p and sum(x["armor"] for x in p) > 0:
        placas.append((m, sum(x["armor"] for x in p), max(x["toughness"] for x in p), max(x["knockbackResistance"] for x in p),
                       max(x["durability"] for x in p)))

linhas = ["## Materiais | Tinkers' Material Rankings"]


def quest(qid, titulo, historia, *texto):
    linhas.append(f"@{qid} | {titulo}")
    linhas.append(f"S {historia}")
    linhas.extend(f"- {t}" for t in texto)


def lista(itens, n=10):
    return [f"{i}. {t}" for i, t in enumerate(itens[:n], 1)]


quest("rank_guia", "Reading the Rankings", "Every metal has a story. These pages tell you which ones are worth the trip.",
      f"These rankings list the {len(MATERIAIS)} materials you can actually get in this pack, with the numbers Modern Foundry gives them.",
      "A tool takes its head stats from the head part, then the handle and binding multiply them. The best tool mixes materials.",
      "Mining tier decides which blocks a tool can break: wood, gold, stone, iron, diamond, netherite.",
      "Every material also brings traits. Hover over a part in the Part Builder or read the encyclopedia to see them.",
      "Tip: open each quest here to see the top ten for that job.")
por_mineracao = sorted(cabecas, key=lambda x: (TIER.get(x[1]["tier"], 0), x[1]["miningSpeed"]), reverse=True)
quest("rank_mineracao", "Best for Mining", "Fast heads dig fast. High tiers dig anything.",
      "Ranked by mining tier, then mining speed:",
      *lista([f"{nome(m)}: {TIER_NOME.get(h['tier'], h['tier'])} tier, speed {num(h['miningSpeed'])}" for m, h in por_mineracao]))
por_ataque = sorted(cabecas, key=lambda x: (x[1]["attack"], x[1]["durability"]), reverse=True)
quest("rank_ataque", "Best for Weapons", "Some metals were born to cut.",
      "Ranked by attack from the head part:",
      *lista([f"{nome(m)}: attack {num(h['attack'])}, durability {num(h['durability'])}" for m, h in por_ataque]))
por_durabilidade = sorted(cabecas, key=lambda x: x[1]["durability"], reverse=True)
quest("rank_durabilidade", "Toughest Heads", "Fewer trips to the repair kit.",
      "Ranked by head durability:",
      *lista([f"{nome(m)}: {num(h['durability'])}" for m, h in por_durabilidade]))
por_cabo = sorted(cabos, key=lambda x: x[1]["durability"] + x[1]["miningSpeed"] + x[1]["meleeSpeed"] + x[1]["attackDamage"], reverse=True)
quest("rank_cabos", "Best Handles", "A good grip makes the whole tool better.",
      "Handles multiply the head: durability, mining speed, attack speed and attack. Ranked by the sum of the four:",
      *lista([f"{nome(m)}: durability {pct(h['durability'])}, mining {pct(h['miningSpeed'])}, attack speed {pct(h['meleeSpeed'])}, attack {pct(h['attackDamage'])}"
              for m, h in por_cabo]))
por_armadura = sorted(placas, key=lambda x: (x[1], x[2], x[4]), reverse=True)
quest("rank_armadura", "Best Armor Plating", "Wear the best of what you dug up.",
      "Ranked by the armor of a full set of plating (helmet, chestplate, leggings and boots), then toughness:",
      *lista([f"{nome(m)}: armor {num(a)}, toughness {num(t)}" + (f", knockback resistance {k * 100:.0f}%" if k else "") + f", up to {num(d)} durability"
              for m, a, t, k, d in por_armadura]))
por_arco = sorted(arcos, key=lambda x: x[1]["velocity"] + x[1]["drawSpeed"] + x[1]["accuracy"], reverse=True)
quest("rank_arcos", "Best Bow Limbs", "The bow is only as good as its limbs.",
      "Ranked by velocity, draw speed and accuracy together:",
      *lista([f"{nome(m)}: velocity {pct(h['velocity'])}, draw speed {pct(h['drawSpeed'])}, accuracy {pct(h['accuracy'])}, durability {num(h['durability'])}"
              for m, h in por_arco]))
grupos = {}
for m, h in cabecas:
    grupos.setdefault(h["tier"], []).append(nome(m))
quest("rank_tiers", "Mining Tiers", "What each metal can break.",
      *[f"{TIER_NOME.get(t, t).capitalize()}: {', '.join(sorted(grupos[t]))}." for t in sorted(grupos, key=lambda t: -TIER.get(t, 0))])


# ---------- one quest per material: stats, traits, where it comes from and what sets it apart
NOMES_ITENS, MODS = {}, {}
import tomllib, sys
sys.path.insert(0, str(RAIZ / "tools"))
import pack
for jar in pack.mod_jars():
    try:
        z = zipfile.ZipFile(jar)
        nomes = z.namelist()
    except Exception:
        continue
    for n in nomes:
        if re.fullmatch(r"assets/[^/]+/lang/en_us\.json", n):
            try:
                NOMES_ITENS.update(json.loads(z.read(n)))
            except Exception:
                pass
    if "META-INF/neoforge.mods.toml" in nomes:
        try:
            for m in tomllib.loads(z.read("META-INF/neoforge.mods.toml").decode("utf-8", "replace")).get("mods", []):
                MODS[m["modId"]] = m.get("displayName", m["modId"])
        except Exception:
            pass
NOMES_ITENS.update(LANG)

# how to get the metals this pack adds (the rest come with Modern Foundry or their own mod)
ORIGEM = {
    "cast_iron": "Cast iron from Create Big Cannons or TFMG: iron smelted again in a blast furnace or cast in a foundry.",
    "nickel": "Nickel from Oritech or TFMG ores.",
    "titanium": "Titanium from Cosmonautics: titanium ore found off-world.",
    "titanium_alloy": "Titanium alloy from Cosmonautics, made from titanium.",
    "thaumium": "Thaumium from Thaumaturge: iron transmuted with vis.",
    "biosteel": "Biosteel from Oritech: iron and raw biopolymer in the foundry or a heated Create mixer.",
    "energite": "Energite from Oritech: nickel and fluxite.",
    "mithril": "Mithril from Iron's Spells 'n Spellbooks: rare deep ore.",
    "adamant": "Adamant from Oritech: just nickel and diamond (even in a crafting table). Cheap for a netherite-tier metal.",
    "duratium": "Duratium from Oritech: platinum and netherite in the foundry, or in the atomic forge.",
    "nethersteel": "Nethersteel from Create Big Cannons: cast iron and netherite scrap.",
    "pyrium": "Pyrium from Iron's Spells 'n Spellbooks.",
    "void_metal": "Void metal from Thaumaturge: late thaumaturgy.",
    "prometheum": "Prometheum from Oritech: the atomic forge fuses a Heisenberg compensator with two overcharged crystals from the particle accelerator. The most expensive metal of the pack: Tinkers tools of it outlast, outmine and outhit even Oritech's own promethium tools.",
}
NOMES_STAT = {"head": "head", "handle": "handle", "binding": "binding", "limb": "bow limb", "grip": "bow grip", "bowstring": "bowstring",
              "armor": "armor plating", "maille": "armor", "arrow_head": "arrow head", "arrow_shaft": "arrow shaft", "fletching": "fletching",
              "repair_kit": "repair kit", "shield_core": "shield core", "skull": "skull", "cuirass": "cuirass", "slime": "slime"}


def trait_txt(entrada):
    tid, _, nivel = entrada.partition("@")
    ns, nome_t = tid.split(":")
    titulo = NOMES_ITENS.get(f"modifier.{ns}.{nome_t}", nome_t.replace("_", " ").title())
    if nivel and nivel != "1":
        titulo += " " + {"2": "II", "3": "III", "4": "IV", "5": "V"}.get(nivel, nivel)
    desc = NOMES_ITENS.get(f"modifier.{ns}.{nome_t}.description", "").rstrip(".")
    return f"{titulo}: {desc}." if desc else titulo


def usos(m):
    tipos = []
    for s in m["stats"]:
        t = re.match(r"(\w+)", s).group(1)
        t = {"HeadMaterialStats": "head", "HandleMaterialStats": "handle", "LimbMaterialStats": "limb", "GripMaterialStats": "grip",
             "PlatingMaterialStats": "armor", "SkullStats": "skull", "SlimeStats": "slime", "RepairStats": "repair_kit"}.get(t, t.lower())
        if t not in tipos:
            tipos.append(t)
    return [NOMES_STAT.get(t, t.replace("_", " ")) for t in tipos]


por_tier = {}
for m, h in cabecas:
    por_tier.setdefault(h["tier"], []).append((m, h))


def destaques(m, h):
    """what sets the head apart among the materials of the same mining tier"""
    grupo = por_tier[h["tier"]]
    saida = []
    if len(grupo) < 3:
        return saida
    for campo, nome_c in (("durability", "durability"), ("attack", "attack"), ("miningSpeed", "mining speed")):
        ordem = sorted(grupo, key=lambda x: -x[1][campo])
        pos = [x[0]["id"] for x in ordem].index(m["id"])
        if pos == 0:
            saida.append(f"the highest {nome_c} of its tier")
        elif pos == 1:
            saida.append(f"the second highest {nome_c} of its tier")
        elif pos == len(ordem) - 1:
            saida.append(f"the lowest {nome_c} of its tier")
    return saida


MAT_QUESTS = []
TIER_TITULO = {0: "Tier 0", 1: "Tier 1", 2: "Tier 2", 3: "Tier 3", 4: "Tier 4"}
contagem = {}
for m in sorted(MATERIAIS, key=lambda m: (m["tier"], nome(m))):
    mid = m["id"].split(":")[1]
    n = contagem.get(m["tier"], 0)
    contagem[m["tier"]] = n + 1
    MAT_QUESTS.append({"qid": f"mat_{mid}", "icon": m["first_item"], "col": n % 12, "row": 4 + sum(
        (c + 11) // 12 for t, c in contagem.items() if t < m["tier"]) + n // 12 + m["tier"] * 0.5})
    texto = []
    item_nome = NOMES_ITENS.get("item." + m["first_item"].replace(":", "."), NOMES_ITENS.get("block." + m["first_item"].replace(":", "."), m["first_item"].split(":")[1].replace("_", " ").title()))
    ns = m["first_item"].split(":")[0]
    if mid in ORIGEM:
        texto.append("How: " + ORIGEM[mid])
    else:
        texto.append(f"How: from {item_nome}" + ("" if ns in ("minecraft", "modernfoundry") else f" ({MODS.get(ns, ns)})") + ".")
    texto.append(f"Material tier {m['tier']}. Used for: {', '.join(usos(m))}.")
    h = stats(m, "HeadMaterialStats")
    if h:
        h = h[0]
        texto.append(f"Head: {num(h['durability'])} durability, {num(h['attack'])} attack, {num(h['miningSpeed'])} mining speed, mines up to {TIER_NOME.get(h['tier'], h['tier'])}.")
        d = destaques(m, h)
        if d:
            texto.append("Stands out: " + "; ".join(d) + ".")
    c = stats(m, "HandleMaterialStats")
    if c:
        c = c[0]
        texto.append(f"Handle: durability {pct(c['durability'])}, attack {pct(c['attackDamage'])}, attack speed {pct(c['meleeSpeed'])}, mining speed {pct(c['miningSpeed'])}.")
    a = stats(m, "LimbMaterialStats")
    if a:
        a = a[0]
        texto.append(f"Bow limb: {num(a['durability'])} durability, velocity {pct(a['velocity'])}, draw speed {pct(a['drawSpeed'])}, accuracy {pct(a['accuracy'])}.")
    p = stats(m, "PlatingMaterialStats")
    if p and sum(x["armor"] for x in p) > 0:
        kb = max(x["knockbackResistance"] for x in p)
        texto.append(f"Armor: {num(sum(x['armor'] for x in p))} armor for a full set, toughness {num(max(x['toughness'] for x in p))}"
                     + (f", {kb * 100:.0f}% knockback resistance" if kb else "") + f", up to {num(max(x['durability'] for x in p))} durability per piece.")
    if m["traits"]:
        texto.extend("Trait: " + trait_txt(t) for t in m["traits"])
    for stat_id, lista_t in (m.get("stat_traits") or {}).items():
        onde = NOMES_STAT.get(stat_id.split(":")[1], stat_id.split(":")[1].replace("_", " "))
        texto.extend(f"Trait on {onde}: " + trait_txt(t) for t in lista_t)
    if len(texto) < 2:
        texto.append("Tip: open the Encyclopedia of Tinkering to see every part it can make.")
    linhas.append(f"@mat_{mid} | {nome(m)}")
    linhas.append(f"S {'The best metal there is.' if mid == 'prometheum' else 'Know your material before you forge with it.'}")
    linhas.extend(f"- {t.replace('&', 'and')}" for t in texto)
(AQUI / "material_quests.json").write_text(json.dumps(MAT_QUESTS, indent=1))
(AQUI / "en/40_Materials.txt").write_text("\n".join(linhas) + "\n", encoding="utf-8")
print(f"{len(MATERIAIS)} materials, {len(cabecas)} heads, {len(placas)} platings, {len(arcos)} limbs")
