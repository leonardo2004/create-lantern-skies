#!/usr/bin/env python3
"""Builds the Lantern Skies quest book (FTB Quests) into pack/overrides.

    python3 gerar.py [--check-only]

Structure (positions, tasks, dependencies, rewards) lives in conteudo_*.py; every text shown in game lives in
en/*.txt (the Portuguese strings still inside conteudo_*.py are ignored). Colors and shapes: estilo.py.

IDs come from each quest's internal name (qid) and task order, exactly like the book of the earlier pack
versions, so worlds that already played keep their progress. Never rename a qid or reorder its tasks."""
import glob, hashlib, io, json, math, os, shutil, sys, zipfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path[:0] = [str(AQUI), str(AQUI.parent / "tools")]
from en_loader import load
from estilo import GRUPOS, CORES, FORMAS, FORMAS_CAPITULO, LUZES, luz_da_quest
import pack

SAIDA = pack.ROOT / "pack/overrides/config/ftbquests/quests"

CAPITULOS, QUESTS = {}, {}
atual = None


def C(chave, grupo, titulo, icone):
    global atual
    atual = chave
    CAPITULOS[chave] = dict(grupo=grupo, icone=icone)


def Q(qid, col, lin, titulo, icone, tarefas, deps, linhas, premio="", dep_um=False, dep_min=0, tamanho=0.0, forma="", opcional=False):
    assert qid not in QUESTS, qid
    QUESTS[qid] = dict(cap=atual, pos=(col, lin), icone=icone, tarefas=tarefas.split(), deps=deps.split(),
                       premio=premio.split(), dep_um=dep_um, dep_min=dep_min, tamanho=tamanho, forma=forma, opcional=opcional)


for nome in ("conteudo_magia_mundo.py", "conteudo_tecnologia.py", "conteudo_lanternas_espaco.py", "conteudo_rotas.py",
             "conteudo_novos.py", "conteudo_addons.py", "conteudo_thaum_mundos.py", "conteudo_obra_exploracao.py", "conteudo_inicio_armazem.py",
             "conteudo_encruzilhada.py", "conteudo_gourmet.py", "conteudo_apothic.py", "conteudo_materiais.py", "conteudo_energistics.py"):
    exec((AQUI / nome).read_text(encoding="utf-8"))

ORDEM = ["Inicio", "Encruzilhada", "Armazenamento", "Logistica", "Engenheiro", "Latao", "Industria", "Aeronautica",
         "Oritech", "OritechAvancado", "Energistics", "Ferreiro", "Materiais", "Arcanista", "Ferro", "Thaum", "ThaumArtes", "Lanternas",
         "LanternasPoder", "MundosLuz", "Cosmos", "Explorador", "Masmorras", "Criaturas", "Cozinha", "Arquiteto",
         "Obra", "Paletas", "Planetas", "Nuclear", "Abismo", "Ferrovia", "Tfmg", "NewAge", "Artilharia", "Oficina", "Comida", "Estrogen", "Gourmet", "Spawners", "Encantamento"]
assert sorted(ORDEM) == sorted(CAPITULOS), set(ORDEM) ^ set(CAPITULOS)
ANTIGAS = json.loads((AQUI / "recompensas_antigas.json").read_text())
TAMANHOS_BANNER = json.loads((AQUI / "banners.json").read_text())

erros = []

# ---------- English texts
TITULOS, TEXTOS = load(AQUI / "en")
for qid, v in QUESTS.items():
    t = TEXTOS.get(qid)
    if not t:
        erros.append(f"{qid}: no English text")
    elif t["chapter"] != v["cap"]:
        erros.append(f"{qid}: text is in chapter {t['chapter']}, quest is in {v['cap']}")
    elif not t["title"] or not t["story"] or not t["lines"]:
        erros.append(f"{qid}: title, story and at least one line are required")
    elif "&" in t["story"] + "".join(t["lines"]):
        erros.append(f"{qid}: '&' in a text would be read as a color code")
erros += [f"text without quest: {q}" for q in TEXTOS if q not in QUESTS]
erros += [f"chapter without title: {c}" for c in CAPITULOS if c not in TITULOS]
if erros:
    sys.exit("\n".join(erros))

# ---------- catalog of items, structures and dimensions in this pack
itens, estruturas = set(), set()
dimensoes = {"minecraft:overworld", "minecraft:the_nether", "minecraft:the_end"}


def varrer(z):
    for n in z.namelist():
        p = n.split("/")
        if n.startswith("assets/") and n.endswith("lang/en_us.json"):
            for k in json.loads(z.read(n), strict=False):
                s = k.split(".")
                if len(s) == 3 and s[0] in ("item", "block"):
                    itens.add(s[1] + ":" + s[2])
        elif n.startswith("assets/") and n.endswith(".json") and p[2:4] == ["models", "item"] and len(p) == 5:
            itens.add(p[1] + ":" + p[4][:-5])
        elif n.startswith("data/") and n.endswith(".json") and "/tags/worldgen/structure/" in n:
            estruturas.add("#" + p[1] + ":" + "/".join(p[5:])[:-5])
        elif n.startswith("data/") and n.endswith(".json") and "/worldgen/structure/" in n:
            estruturas.add(p[1] + ":" + "/".join(p[4:])[:-5])
        elif len(p) == 4 and p[0] == "data" and p[2] == "dimension" and n.endswith(".json"):
            dimensoes.add(p[1] + ":" + p[3][:-5])
        elif n.startswith("META-INF/jarjar/") and n.endswith(".jar"):
            varrer(zipfile.ZipFile(io.BytesIO(z.read(n))))


for jar in [pack.MC_JAR] + pack.mod_jars():
    varrer(zipfile.ZipFile(jar))
estruturas.add("#minecraft:village")


def item(i, onde):
    if i not in itens:
        erros.append(f"{onde}: unknown item {i}")
    return {"count": 1, "id": i}


def hid(s):
    h = hashlib.sha256(s.encode()).hexdigest()[:16].upper()
    return "%X" % (int(h[0], 16) & 7) + h[1:]


class L(int):
    pass


def snbt(o, i=0):
    p = "\t" * (i + 1)
    if isinstance(o, bool): return "true" if o else "false"
    if isinstance(o, L): return f"{int(o)}L"
    if isinstance(o, int): return str(o)
    if isinstance(o, float): return f"{round(o, 4)}d"
    if isinstance(o, str): return json.dumps(o, ensure_ascii=False)
    if isinstance(o, list): return "[]" if not o else "[\n" + "".join(p + snbt(v, i + 1) + "\n" for v in o) + "\t" * i + "]"
    if not o: return "{ }"
    return "{\n" + "".join(f"{p}{k if k.replace('_', '').isalnum() else json.dumps(k)}: {snbt(v, i + 1)}\n" for k, v in o.items()) + "\t" * i + "}"


def cor(hexa, texto):
    return f"&{hexa}{texto}"


lang = {"file.0000000000000001.title": cor("#FFD36B", "Lantern Skies")}
tabelas = {}
for g, (titulo, c) in GRUPOS.items():
    lang[f"chapter_group.{hid('group:' + g)}.title"] = cor(c, titulo)

NOMES_LUZ = {k: k.capitalize() for k in LUZES}


def tarefa(qid, k, texto):
    tid = hid(f"task:{qid}:t{k}")
    o = {"id": tid}
    if texto == "check":
        o["type"] = "checkmark"
    elif texto.startswith("dim:"):
        if texto[4:] not in dimensoes:
            erros.append(f"{qid}: unknown dimension {texto[4:]}")
        o.update(type="dimension", dimension=texto[4:])
    elif texto.startswith("struct:"):
        s = texto[7:]
        if s not in estruturas:
            erros.append(f"{qid}: unknown structure {s}")
        o.update(type="structure", structure=s)
    elif texto.startswith("adv:"):
        nome = texto[4:]
        c = nome.removeprefix("cor_")
        anel = "createlanterns:power_ring" if nome in ("anel", "cor_green") else f"createlanterns:{c}_power_ring"
        o.update(type="advancement", advancement="caminhos:" + nome, criterion="", icon=item(anel, qid))
        lang[f"task.{tid}.title"] = "A ring of any light" if nome == "anel" else f"Wear the {NOMES_LUZ[c]} Ring"
    else:
        nome, _, n = texto.partition("*")
        o.update(type="item", item=item(nome, qid))
        if n:
            o["count"] = L(int(n))
    return o


def pilha(rid, i, n, onde):
    o = {"id": rid, "type": "item", "item": item(i, onde)}
    if n > 1:
        o["count"] = n
    return o


def premios(qid, v):
    if qid in ANTIGAS:
        lista = ANTIGAS[qid]
    else:
        lista = []
        for k, p in enumerate(v["premio"] or ["xp:2"], 1):
            if p.startswith("escolha:"):
                lista.append([f"r{k}", "escolha", [[f"op{n}", o.split("*")[0], int(o.split("*")[1])] for n, o in enumerate(p[8:].split("|"), 1)]])
            elif p.startswith("xp:"):
                lista.append([f"r{k}", "xp", int(p[3:])])
            else:
                nome, _, n = p.partition("*")
                lista.append([f"r{k}", "item", nome, int(n or 1)])
    saida = []
    for r in lista:
        rid = hid(f"reward:{qid}:{r[0]}")
        if r[1] == "xp":
            saida.append({"id": rid, "type": "xp_levels", "xp_levels": r[2]})
        elif r[1] == "item":
            saida.append(pilha(rid, r[2], r[3], qid))
        else:
            tb = hid(f"table:{qid}:{r[0]}")
            tabelas[f"escolha_{qid}"] = {"id": tb, "order_index": len(tabelas), "loot_size": 1,
                                         "rewards": [pilha(hid(f"tr:{qid}:{n}"), i, c, qid) for n, i, c in r[2]]}
            lang[f"reward_table.{tb}.title"] = "Choose a gift"
            saida.append({"id": rid, "type": "choice", "table_id": L(int(tb, 16))})
    return saida


PREFIXOS = {"How": "&e", "How (biological)": "&e", "How (oil)": "&e", "How to find them": "&e", "Tip": "&a",
            "Warning": "&c", "Try it": "&b"}


def colorir(s):
    cab, sep, resto = s.partition(": ")
    return f"{PREFIXOS[cab]}{cab}:&r {resto}" if sep and cab in PREFIXOS else s


def descricao(qid):
    t = TEXTOS[qid]
    linhas = [f"&7&o{t['story']}&r", ""]
    if qid.startswith("enc_") and qid not in ("enc_hub", "enc_nove"):
        caps = []
        for d in QUESTS[qid]["deps"]:
            ch = QUESTS[d]["cap"]
            if ch != "Encruzilhada" and ch not in caps:
                caps.append(ch)
        linhas += ["&6Bridge:&r " + " &7+&r ".join(f"{cor(CORES[c], TITULOS[c])}&r" for c in caps), ""]
    return linhas + [colorir(s) for s in t["lines"]]


# ---------- quests
def xy(col, lin):
    return col * 1.75, lin * 1.5


capitulos = {}
for n, chave in enumerate(ORDEM):
    c = CAPITULOS[chave]
    cid = hid("chapter:" + chave)
    lang[f"chapter.{cid}.title"] = cor(CORES[chave], TITULOS[chave])
    lista, ocupado = [], {}
    for qid, v in QUESTS.items():
        if v["cap"] != chave:
            continue
        col, lin = v["pos"]
        if (col, lin) in ocupado:
            erros.append(f"{qid} overlaps {ocupado[(col, lin)]}")
        ocupado[(col, lin)] = qid
        i = hid("quest:" + qid)
        x, y = xy(col, lin)
        o = {"id": i, "x": float(x), "y": float(y), "icon": item(v["icone"], qid),
             "tasks": [tarefa(qid, k, t) for k, t in enumerate(v["tarefas"], 1)], "rewards": premios(qid, v)}
        for d in v["deps"]:
            if d not in QUESTS:
                erros.append(f"{qid}: unknown dependency {d}")
        if v["deps"]: o["dependencies"] = [hid("quest:" + d) for d in v["deps"]]
        if v["dep_um"]: o["dependency_requirement"] = "one_completed"
        if v["dep_min"]: o["min_required_dependencies"] = v["dep_min"]
        if v["tamanho"]: o["size"] = float(v["tamanho"])
        if v["forma"]: o["shape"] = v["forma"]
        if v["opcional"]: o["optional"] = True
        if qid == "enc_nove": o["hide_dependency_lines"] = True  # 19 lines into one node would hide the map
        luz = luz_da_quest(qid)
        if luz:
            o["tags"] = [f"light_{luz}"]
        lista.append(o)
        lang[f"quest.{i}.title"] = TEXTOS[qid]["title"]
        lang[f"quest.{i}.quest_desc"] = descricao(qid)
    capitulos[chave] = {"id": cid, "group": hid("group:" + c["grupo"]), "order_index": n, "filename": chave.lower(),
                        "icon": item(c["icone"], chave),
                        "default_quest_shape": FORMAS_CAPITULO.get(chave) or FORMAS[c["grupo"]],
                        "default_hide_dependency_lines": False, "quests": lista, "quest_links": [], "images": []}


# ---------- quest links
def ligar(chave, qid, x, y, tamanho):
    capitulos[chave]["quest_links"].append({"id": hid(f"link:{chave}:{qid}"), "linked_quest": hid("quest:" + qid),
                                            "x": float(x), "y": float(y), "shape": "diamond", "size": tamanho})


for qid, col, lin in LINKS_ENCRUZILHADA:
    if qid not in QUESTS:
        erros.append(f"link to unknown quest {qid}")
        continue
    ligar("Encruzilhada", qid, *xy(col, lin), 1.0)
    # here the links only feed the bridges: hide the lines between two old quests that happen to be related
    if QUESTS[qid]["deps"]:
        capitulos["Encruzilhada"]["quest_links"][-1]["dep_line_visibility"] = {hid("quest:" + d): False for d in QUESTS[qid]["deps"]}


def nos(chave):
    """(x, y, size) of everything placed in a chapter."""
    cap = capitulos[chave]
    return [(q["x"], q["y"], q.get("size", 1.0)) for q in cap["quests"]] + \
           [(l["x"], l["y"], l["size"]) for l in cap["quest_links"]]


def distancia_segmento(p, a, b):
    ax, ay, bx, by, px, py = *a, *b, *p
    dx, dy = bx - ax, by - ay
    t = 0.0 if dx == dy == 0 else max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)


def vaga(chave, ancora):
    """A free spot next to the anchor quest, away from other nodes and dependency lines."""
    ax, ay = xy(*QUESTS[ancora]["pos"])
    segmentos = []
    for qid, v in QUESTS.items():
        if v["cap"] != chave:
            continue
        for d in v["deps"]:
            if QUESTS[d]["cap"] == chave:
                segmentos.append((xy(*QUESTS[d]["pos"]), xy(*v["pos"])))
    passos = [(0, 1.25), (1.2, 0), (-1.2, 0), (0, -1.25), (1.2, 1.0), (-1.2, 1.0), (1.2, -1.0), (-1.2, -1.0),
              (0, 2.0), (1.75, 0.75), (-1.75, 0.75), (2.2, 0), (-2.2, 0), (0.9, 2.0), (-0.9, 2.0), (0, -2.2),
              (2.2, 1.5), (-2.2, 1.5), (0, 3.0), (3.0, 0), (-3.0, 0)]
    for folga in (0.55, 0.35, 0.0):
        for dx, dy in passos:
            p = (ax + dx, ay + dy)
            if any(math.hypot(p[0] - x, p[1] - y) < 0.75 + 0.5 * s for x, y, s in nos(chave)):
                continue
            if any(distancia_segmento(p, a, b) < folga for a, b in segmentos if (ax, ay) not in (a, b) or folga > 0.4):
                continue
            return p
    erros.append(f"{chave}: no free spot for a link next to {ancora}")
    return ax, ay + 4


# each chapter that feeds a bridge shows a small link to it, next to the quest that leads there
for qid, v in QUESTS.items():
    if v["cap"] != "Encruzilhada" or qid in ("enc_hub", "enc_nove"):
        continue
    vistos = set()
    for d in v["deps"]:
        chave = QUESTS[d]["cap"]
        if chave not in ("Encruzilhada", "Inicio") and chave not in vistos:
            vistos.add(chave)
            ligar(chave, qid, *vaga(chave, d), 0.8)
            outros = {hid("quest:" + o): False for o in v["deps"] if QUESTS[o]["cap"] != chave}
            if outros:
                capitulos[chave]["quest_links"][-1]["dep_line_visibility"] = outros

# ---------- chapter banners
for chave, cap in capitulos.items():
    if chave not in TAMANHOS_BANNER:  # banner art ships inside the Core jar; chapters added later have none
        continue
    caixa = nos(chave)
    esquerda = min(x - s / 2 for x, y, s in caixa)
    direita = max(x + s / 2 for x, y, s in caixa)
    topo = min(y - s / 2 for x, y, s in caixa)
    largura_px, altura_px = TAMANHOS_BANNER[chave]
    altura = 1.5
    largura = altura * largura_px / altura_px
    cap["images"].append({"x": float((esquerda + direita) / 2), "y": float(topo - 0.45 - altura / 2),
                          "width": float(largura), "height": float(altura), "rotation": 0.0,
                          "image": f"caminhos:textures/gui/quests/banner_{chave.lower()}.png", "order": 0})

# ---------- cycles and duplicate ids
visto = {}


def ciclo(q):
    if visto.get(q) == 1:
        erros.append("cycle at " + q)
        return
    if visto.get(q) == 2:
        return
    visto[q] = 1
    for d in QUESTS[q]["deps"]:
        if d in QUESTS:
            ciclo(d)
    visto[q] = 2


for q in QUESTS:
    ciclo(q)
ids = [x for c in capitulos.values() for q in c["quests"] for x in [q["id"]] + [t["id"] for t in q["tasks"]] + [r["id"] for r in q["rewards"]]]
ids += [l["id"] for c in capitulos.values() for l in c["quest_links"]]
assert len(ids) == len(set(ids)), "duplicate ids"

links = sum(len(c["quest_links"]) for c in capitulos.values())
print(len(QUESTS), "quests,", len(capitulos), "chapters,", links, "quest links,", len(tabelas), "choice tables")
if erros:
    sys.exit("\n".join(erros))
if "--check-only" in sys.argv:
    sys.exit(0)

shutil.rmtree(SAIDA, ignore_errors=True)
for sub in ("chapters", "reward_tables", "lang"):
    (SAIDA / sub).mkdir(parents=True)


def grava(rel, dado):
    (SAIDA / rel).write_text(snbt(dado) + "\n", encoding="utf-8")


grava("data.snbt", {"version": 13, "default_reward_team": False, "default_consume_items": False,
                    "default_quest_shape": "circle", "fallback_locale": "en_us"})
grava("chapter_groups.snbt", {"chapter_groups": [{"id": hid("group:" + g)} for g in GRUPOS]})
for chave, c in capitulos.items():
    grava(f"chapters/{c['filename']}.snbt", c)
for nome, t in tabelas.items():
    grava(f"reward_tables/{nome}.snbt", t)
grava("lang/en_us.snbt", lang)
print("written to", SAIDA)
