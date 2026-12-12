# ====================================================================== FERRAMENTAS DE CONSTRUCAO
C("Obra", "Construcao", "Building Tools", "constructionwand:iron_wand")

Q("ob_inicio", 0, 0, "Building Site", "minecraft:scaffolding", "check", "",
  [], "xp:3", tamanho=1.6, forma="hexagon")
# varinha
Q("ob_varinha", 2, -2, "First Wand", "constructionwand:stone_wand", "constructionwand:stone_wand", "",
  [], "constructionwand:iron_wand")
Q("ob_varinha_dim", 3.5, -2, "Better Wand", "constructionwand:diamond_wand", "constructionwand:diamond_wand", "",
  [], "xp:8")
Q("ob_varinha_opcoes", 5, -2, "Options and Randomness", "constructionwand:iron_wand", "check", "",
  [], "xp:5")
Q("ob_anjo", 6.5, -2.7, "Angel Core", "constructionwand:core_angel", "constructionwand:core_angel", "",
  [], "xp:5", opcional=True)
Q("ob_destruir", 6.5, -1.3, "Destruction Core", "constructionwand:core_destruction", "constructionwand:core_destruction", "",
  [], "xp:5", opcional=True)
# effortless
Q("ob_roda", 2, 0, "Shape Wheel", "minecraft:brick_wall", "check", "",
  [], "xp:8")
Q("ob_espelho", 3.5, 0, "Mirror and Repeat", "minecraft:glass_pane", "check", "",
  [], "xp:8")
Q("ob_sorteio", 5, 0, "Randomizer", "effortlessbuilding:randomizer_tool", "effortlessbuilding:randomizer_tool", "",
  [], "xp:10", tamanho=1.4)
# projetos
Q("ob_canhao", 2, 2, "Blueprint Cannon", "create:schematicannon", "create:schematicannon create:schematic_table", "",
  [], "xp:12")
Q("ob_cinzel", 3.5, 2, "Chisel Variants", "rechiseled:chisel", "rechiseled:chisel", "",
  [], "xp:5")
maestria("mestre_obra", "Obra", 9, 0, "", "constructionwand:diamond_wand",
  "ob_varinha_dim ob_varinha_opcoes ob_roda ob_espelho ob_sorteio ob_canhao ob_cinzel", 4,
  [""], "xp:20")

# ====================================================================== PALETAS DE BLOCOS
C("Paletas", "Construcao", "Block Palettes", "minecraft:painting")

Q("pal_guia", 0, 0, "How to Use a Palette", "minecraft:painting", "check", "",
  [], "xp:3", tamanho=2.0, forma="hexagon")

PALETAS = [
 ("rustica", "", "", "minecraft:spruce_planks",
  "oak_planks spruce_log cobblestone spruce_stairs",
  "",
  "", ""),
 ("medieval", "Vila Medieval", "", "minecraft:stone_bricks",
  "stone_bricks white_wool dark_oak_log cobblestone",
  "",
  "", ""),
 ("deserto", "", "", "minecraft:smooth_sandstone",
  "smooth_sandstone cut_sandstone acacia_planks orange_terracotta",
  "",
  "", ""),
 ("neve", "", "", "minecraft:spruce_log",
  "stripped_spruce_log spruce_planks stone snow_block",
  "",
  "", ""),
 ("mediterraneo", "", "", "minecraft:white_terracotta",
  "white_concrete blue_terracotta bricks oak_planks",
  "",
  "", ""),
 ("floresta", "", "", "minecraft:mossy_cobblestone",
  "mossy_cobblestone dark_oak_planks oak_log moss_block",
  "",
  "", ""),
 ("profundezas", "", "cinza escuro", "minecraft:deepslate_bricks",
  "deepslate_bricks polished_deepslate deepslate_tiles dark_oak_planks",
  "",
  "", ""),
 ("moderna", "Casa Moderna", "", "minecraft:white_concrete",
  "white_concrete gray_concrete glass birch_planks",
  "",
  "", ""),
 ("industrial", "", "", "minecraft:bricks",
  "bricks polished_andesite iron_bars stripped_dark_oak_log",
  "",
  "", ""),
 ("outono", "", "", "minecraft:mud_bricks",
  "mud_bricks packed_mud spruce_planks orange_terracotta",
  "",
  "", ""),
 ("jardim", "", "", "minecraft:birch_planks",
  "birch_planks dark_oak_log red_terracotta gravel",
  "",
  "", ""),
 ("claro", "", "", "minecraft:polished_diorite",
  "polished_diorite pink_terracotta oak_planks stripped_birch_log",
  "",
  "", ""),
 ("pedra_negra", "", "", "minecraft:polished_blackstone_bricks",
  "polished_blackstone_bricks blackstone smooth_basalt crimson_planks",
  "",
  "", ""),
]
for n, (chave, nome, cores, icone, blocos, uso, onde, mistura) in enumerate(PALETAS):
    Q(f"pal_{chave}", (n % 5) * 1.6 - 3.2, 2 + (n // 5) * 1.8, nome, icone,
      " ".join(f"minecraft:{b}*8" for b in blocos.split()), "",
      [f"Cores: {cores}.", uso, f"Onde conseguir: {onde}.", f"Textura: {mistura}"], "xp:5", opcional=True)
maestria("mestre_paletas", "Paletas", 0, 8, "", "minecraft:painting",
  " ".join(f"pal_{p[0]}" for p in PALETAS), 3, [""], "xp:20")

# ====================================================================== MASMORRAS
C("Masmorras", "Mundo", "Dungeons and Ruins", "minecraft:spawner")

Q("mas_guia", 0, 0, "Before You Go In", "minecraft:shield", "check", "",
  [], "explorerscompass:explorerscompass", tamanho=1.8, forma="hexagon")
LUGARES = [  # id, coluna, linha, nome, icone, estrutura, texto, dificuldade
 ("acampamento", -4, -1.8, "Acampamento Saqueador", "minecraft:crossbow", "dungeons_arise:illager_campsite", "", 1),
 ("torres", -2.4, -1.8, "", "minecraft:iron_sword", "dungeons_arise:bandit_towers", "Torres ligadas, ocupadas por bandidos.", 2),
 ("fundicao", -0.8, -1.8, "", "minecraft:blast_furnace", "dungeons_arise:foundry", "", 2),
 ("mosteiro", 0.8, -1.8, "Mosteiro", "minecraft:bell", "dungeons_arise:monastery", "", 2),
 ("coliseu", 2.4, -1.8, "Coliseu", "minecraft:golden_helmet", "dungeons_arise:coliseum", "Uma arena enorme. Espere combate.", 3),
 ("kayra", 4, -1.8, "", "minecraft:iron_door", "dungeons_arise:keep_kayra", "", 3),
 ("palacio", -4, 1.8, "", "minecraft:gold_block", "dungeons_arise:shiraz_palace", "", 3),
 ("dirigivel", -2.4, 1.8, "", "minecraft:white_wool", "dungeons_arise:small_blimp", "", 2),
 ("farol", -0.8, 1.8, "Farol", "minecraft:lantern", "dungeons_arise:lighthouse", "", 1),
 ("navio", 0.8, 1.8, "Navio Morto-Vivo", "minecraft:skeleton_skull", "dungeons_arise:undead_pirate_ship", "", 3),
 ("peste", 2.4, 1.8, "", "minecraft:fermented_spider_eye", "dungeons_arise:plague_asylum", "", 3),
 ("templo", 4, 1.8, "Templo Infestado", "minecraft:cobweb", "dungeons_arise:infested_temple", "Um templo tomado por pragas.", 3),
 ("t_deserto", -2.4, 3.6, "", "minecraft:sandstone", "betterdeserttemples:desert_temple", "", 2),
 ("t_selva", -0.8, 3.6, "", "minecraft:mossy_cobblestone", "betterjungletemples:jungle_temple", "", 2),
 ("bruxas", 0.8, 3.6, "", "minecraft:cauldron", "betterwitchhuts:witch_hut", "", 1),
 ("ancestral", 2.4, 3.6, "", "minecraft:blackstone", "friendsandfoes:citadel", "Uma cidadela no Nether, ligada ao Wildfire (veja Criaturas).", 3),
]
AVISO = {1: "Perigo: baixo a moderado.", 2: "Perigo: moderado. Leve armadura boa.", 3: ""}
for chave, col, lin, nome, icone, estrutura, texto, d in LUGARES:
    Q(f"mas_{chave}", col, lin, nome, icone, f"struct:{estrutura}", "",
      [texto, AVISO[d], ""], f"xp:{d * 10}", opcional=True)
maestria("mestre_masmorras", "Masmorras", 6.5, 0, "", "minecraft:filled_map",
  " ".join(f"mas_{l[0]}" for l in LUGARES), 5, [""], "xp:40")

# ====================================================================== CRIATURAS
C("Criaturas", "Mundo", "Creatures and Bosses", "mowziesmobs:sol_visage")

Q("cri_guia", 0, 0, "Bestiary", "minecraft:writable_book", "check", "",
  [], tamanho=1.6, forma="hexagon")
CRIATURAS = [  # id, col, lin, nome, icone, tarefa, linhas, xp
 ("couraca", -4, -2, "", "mowziesmobs:wrought_axe", "mowziesmobs:wrought_axe",
  ["", ""], 30),
 ("geada", -2.4, -2, "", "mowziesmobs:ice_crystal", "mowziesmobs:ice_crystal",
  ["", ""], 30),
 ("sol", -0.8, -2, "", "mowziesmobs:sol_visage", "mowziesmobs:sol_visage",
  ["", ""], 35),
 ("naga", 0.8, -2, "Naga", "mowziesmobs:naga_fang", "mowziesmobs:naga_fang",
  ["", ""], 15),
 ("lampiao", 2.4, -2, "", "mowziesmobs:glowing_jelly", "mowziesmobs:glowing_jelly",
  [""], 10),
 ("mascara", 4, -2, "", "mowziesmobs:umvuthana_mask_fury", "check",
  ["", ""], 12),
 ("grottol", -4, 2, "", "minecraft:diamond", "check",
  ["", ""], 15),
 ("caranguejo", -2.4, 2, "", "friendsandfoes:crab_claw", "friendsandfoes:crab_claw",
  [""], 8),
 ("pinguim", -0.8, 2, "Pinguins", "friendsandfoes:penguin_feather", "friendsandfoes:penguin_feather",
  [""], 8),
 ("craca", 0.8, 2, "", "friendsandfoes:barnacle_tooth", "friendsandfoes:barnacle_tooth",
  ["O Barnacle espreita nos oceanos.", ""], 20),
 ("gelomago", 2.4, 2, "", "friendsandfoes:totem_of_freezing", "friendsandfoes:totem_of_freezing",
  ["", ""], 20),
 ("ilusionista", 4, 2, "", "friendsandfoes:totem_of_illusion", "friendsandfoes:totem_of_illusion",
  ["", ""], 20),
 ("wildfire", 5.6, 2, "Fogo Selvagem", "friendsandfoes:wildfire_crown_fragment", "friendsandfoes:wildfire_crown_fragment",
  [""], 25),
]
for chave, col, lin, nome, icone, tarefa_, linhas, xp in CRIATURAS:
    Q(f"cri_{chave}", col, lin, nome, icone, tarefa_, "", linhas, f"xp:{xp}", opcional=True)
# o mundo abaixo
Q("cri_cidade", -2, 4.5, "The Ancestral City", "minecraft:sculk_catalyst", "struct:minecraft:ancient_city", "",
  [], "xp:20")
Q("cri_coracao", 0, 4.5, "Heart of the Deep", "deeperdarker:heart_of_the_deep", "deeperdarker:heart_of_the_deep", "cri_cidade",
  [], "xp:40")
Q("cri_outrolado", 2, 4.5, "The Otherside", "deeperdarker:reinforced_echo_shard", "dim:deeperdarker:otherside", "cri_coracao",
  [], "xp:40", forma="hexagon", tamanho=1.6)
Q("cri_resonarium", 4, 4.5, "Resonarium", "deeperdarker:resonarium", "deeperdarker:resonarium*4", "",
  [], "xp:20", opcional=True)
maestria("mestre_criaturas", "Criaturas", 7.5, 0, "", "mowziesmobs:wrought_helmet",
  " ".join(f"cri_{c[0]}" for c in CRIATURAS) + " cri_outrolado", 5, [""], "xp:40")
