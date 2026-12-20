"""Look of the quest book: group and chapter colors, default quest shapes and lantern tints.
Shared by generate.py (writes the book) and art/quests.py (draws banners, shape, background and theme)."""

# group id: (English title, color)
GRUPOS = {
    "Comeco": ("Start Here", "#FFD36B"),
    "Era1": ("Era I: Cogs and Canvas", "#CFC9B4"),
    "Era2": ("Era II: Brass and Flame", "#F5C95A"),
    "Era3": ("Era III: Sparks and Steel", "#4FE3D1"),
    "Era4": ("Era IV: Logic and Light", "#A596FF"),
    "Espaco": ("Era V: Beyond the Sky", "#7FA8FF"),
    "Magia": ("Arcane Arts", "#C79BFF"),
    "Mundo": ("The Frontier", "#8EE07A"),
    "Construcao": ("Master Builders", "#6FD6E6"),
    "Lanternas": ("Lantern Corps", "#4CF07A"),
}

CORES = {
    "Inicio": "#FFD36B", "Eras": "#F2A94E", "Encruzilhada": "#FFF0C2", "Armazenamento": "#D9B48A", "Logistica": "#E2B04F",
    "Engenheiro": "#CFC9B4", "Latao": "#F5C95A", "Industria": "#FF9F45", "Aeronautica": "#86D0FF",
    "Oritech": "#4FE3D1", "Energistics": "#8E7CFF", "OritechAvancado": "#A596FF", "Ferreiro": "#FF7F4D",
    "Arcanista": "#C48BFF", "Ferro": "#FF7A93", "Thaum": "#B782F0", "ThaumArtes": "#F08FD6",
    "Lanternas": "#4CF07A", "LanternasPoder": "#FFDB4D", "MundosLuz": "#F274D2",
    "Cosmos": "#7FA8FF",
    "Explorador": "#8EE07A", "Masmorras": "#FF6B6B", "Criaturas": "#FFA66B", "Cozinha": "#FFC25C",
    "Arquiteto": "#6FD6E6", "Obra": "#F2C566",
    "Planetas": "#E8825A", "Nuclear": "#B8E65A", "Abismo": "#3AB7C9",
    "Ferrovia": "#D9A05B", "Tfmg": "#E2C24A", "NewAge": "#5AD6FF", "Artilharia": "#C9625A", "Oficina": "#8FE3C8",
    "Comida": "#FFB86B", "Estrogen": "#FF9ECF", "Gourmet": "#FFD27F", "Spawners": "#9AA6B8", "Encantamento": "#B38CFF", "Materiais": "#C9A66B",
}

# default quest shape per group; quests with a shape of their own (gear goals and so on) keep it
FORMAS = {"Comeco": "circle", "Era1": "rsquare", "Era2": "rsquare", "Era3": "rsquare", "Era4": "rsquare", "Magia": "hexagon", "Mundo": "pentagon",
          "Construcao": "square", "Lanternas": "lantern", "Espaco": "octagon"}
FORMAS_CAPITULO = {"Encruzilhada": "diamond"}

# lantern lights, tinted through the theme with the tag light_<id> (same colors as the menu)
LUZES = {"green": "#3EDE68", "yellow": "#FFD63A", "red": "#E83E3A", "orange": "#FF8620", "blue": "#48ACFF",
         "indigo": "#706CE8", "violet": "#EC60CC", "white": "#ECF4FF", "black": "#8474A8"}
MUNDOS_LUZ = {"ml_oa": "green", "ml_korugar": "yellow", "ml_ysmault": "red", "ml_odym": "blue",
              "ml_zamaron": "violet", "ml_okaara": "orange", "ml_ryut": "black"}


def luz_da_quest(qid):
    """Light of a lantern quest, or None."""
    if qid in MUNDOS_LUZ:
        return MUNDOS_LUZ[qid]
    if qid == "lan_lanterna":
        return "green"
    for prefixo in ("cor_", "bat_", "luz_"):
        if qid.startswith(prefixo):
            nome = qid[len(prefixo):].split("_")[0]
            if nome in LUZES:
                return nome
    return None
