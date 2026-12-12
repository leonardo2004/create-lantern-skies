# ====================================================================== FERRAMENTAS DE CONSTRUCAO
C("Obra", "Construcao", "Ferramentas de Obra", "constructionwand:iron_wand")

Q("ob_inicio", 0, 0, "Canteiro de Obras", "minecraft:scaffolding", "check", "",
  ["Dois ajudantes novos: o Effortless Building (formas e repetição) e a varinha de construção (estender paredes).",
   "As teclas estão em Opções > Controles. Se uma não responder, procure ali por conflitos.",
   "As trilhas deste capítulo são independentes. Confirme para marcar que leu."], "xp:3", tamanho=1.6, forma="hexagon")
# varinha
Q("ob_varinha", 2, -2, "Primeira Varinha", "constructionwand:stone_wand", "constructionwand:stone_wand", "",
  ["Clique na face de um bloco e a varinha estende a superfície inteira de uma vez, usando blocos do seu inventário.",
   "Como: material de ferramenta de pedra e dois gravetos, em coluna."], "constructionwand:iron_wand")
Q("ob_varinha_dim", 3.5, -2, "Varinha Melhor", "constructionwand:diamond_wand", "constructionwand:diamond_wand", "",
  ["Varinhas melhores colocam mais blocos por clique. Veja o limite na descrição do item."], "xp:8")
Q("ob_varinha_opcoes", 5, -2, "Opções e Sorteio", "constructionwand:iron_wand", "check", "",
  ["A varinha tem opções: direção, travar em linha, substituir água e plantas, e quais blocos considerar iguais.",
   "Randomizador: com a opção Aleatório ligada, ela sorteia entre os blocos da sua barra rápida. Ponha ali os blocos da paleta; repetir um bloco em mais espaços aumenta a chance dele.",
   "Como: segure a tecla de opções (veja em Controles) e clique com o direito. Segurando a tecla e rolando o mouse, você trava a construção numa direção. A dica do item mostra como desfazer. Confirme depois de testar."], "xp:5")
Q("ob_anjo", 6.5, -2.7, "Núcleo Anjo", "constructionwand:core_angel", "constructionwand:core_angel", "",
  ["Permite colocar blocos atrás de outros e no ar.", "Como: junte o núcleo com a varinha na bancada."], "xp:5", opcional=True)
Q("ob_destruir", 6.5, -1.3, "Núcleo de Demolição", "constructionwand:core_destruction", "constructionwand:core_destruction", "",
  ["Remove os blocos da face apontada.", "Atenção: confira a área antes de clicar."], "xp:5", opcional=True)
# effortless
Q("ob_roda", 2, 0, "Roda de Formas", "minecraft:brick_wall", "check", "",
  ["O Effortless Building constrói linhas, paredes, pisos, rampas, cubos, círculos, cilindros, esferas, pirâmides, cones e cúpulas.",
   "Como: abra a roda de modos (por padrão, a tecla Alt esquerdo), escolha a forma e marque os pontos com cliques.",
   "Dica: o modo Desativar volta à construção normal. Há teclas de desfazer e refazer. Confirme depois de erguer uma parede."], "xp:8")
Q("ob_espelho", 3.5, 0, "Espelho e Repetição", "minecraft:glass_pane", "check", "",
  ["Os modificadores copiam o que você coloca: espelho (comum ou radial) para simetria, e sequência para repetir colunas e janelas.",
   "Como: neste modpack, F8 abre a tela de modificadores.",
   "Atenção: desligue o modificador ao terminar, ou ele continua copiando. Confirme depois de testar."], "xp:8")
Q("ob_sorteio", 5, 0, "Randomizador", "effortlessbuilding:randomizer_tool", "effortlessbuilding:randomizer_tool", "",
  ["Uma ferramenta que mistura blocos nas proporções que você definir, ótima para paredes com cara de antigas.",
   "Como: 3 barras de ferro, 1 flor e 1 redstone; veja o desenho no EMI.",
   "Uso: agache e clique com o botão direito para configurar; role o mouse sobre um bloco para mudar a proporção; clique com o direito para colocar.",
   "Dica: comece com 70% do bloco principal, 20% de um parecido e 10% de um de detalhe."], "xp:10", tamanho=1.4)
# projetos
Q("ob_canhao", 2, 2, "Canhão de Projetos", "create:schematicannon", "create:schematicannon create:schematic_table", "",
  ["No modo sobrevivência, o canhão do Create monta sozinho um projeto usando os blocos que você fornece.",
   "Como: a mesa de projetos grava o arquivo num projeto; o canhão fica ao lado de um baú com materiais e usa pólvora."], "xp:12")
Q("ob_cinzel", 3.5, 2, "Variações no Cinzel", "rechiseled:chisel", "rechiseled:chisel", "",
  ["O cinzel troca um bloco por variações dele, sem gastar material a mais. Dá textura sem mudar a paleta."], "xp:5")
maestria("mestre_obra", "Obra", 9, 0, "Mestre de Obras", "constructionwand:diamond_wand",
  "ob_varinha_dim ob_varinha_opcoes ob_roda ob_espelho ob_sorteio ob_canhao ob_cinzel", 4,
  ["Domine as ferramentas que mais combinam com o seu jeito."], "xp:20")

# ====================================================================== PALETAS DE BLOCOS
C("Paletas", "Construcao", "Paletas de Blocos", "minecraft:painting")

Q("pal_guia", 0, 0, "Como Usar uma Paleta", "minecraft:painting", "check", "",
  ["Cada quest é uma sugestão pronta, com blocos fáceis. Faça na ordem que quiser, ou só consulte.",
   "Regra simples: cerca de 60% no bloco principal, 30% no secundário e 10% no detalhe. A moldura costuma ser mais escura que a parede; o telhado, a parte mais marcante.",
   "Para dar textura, misture blocos parecidos com o randomizador (veja Ferramentas de Obra).",
   "As tarefas pedem uma pequena amostra de cada bloco. Os itens não são consumidos."], "xp:3", tamanho=2.0, forma="hexagon")

PALETAS = [
 ("rustica", "Cabana Rústica", "marrom e cinza", "minecraft:spruce_planks",
  "oak_planks spruce_log cobblestone spruce_stairs",
  "Parede: tábuas de carvalho. Moldura e cantos: troncos de abeto. Base: pedregulho. Telhado: escadas de abeto.",
  "madeira de florestas e taiga; pedregulho de qualquer mina", "pedregulho misturado com andesito e um pouco de pedregulho musgoso na base."),
 ("medieval", "Vila Medieval", "branco, cinza e madeira escura", "minecraft:stone_bricks",
  "stone_bricks white_wool dark_oak_log cobblestone",
  "Térreo: tijolos de pedra. Andar de cima: lã branca como reboco. Vigas: troncos de carvalho escuro. Alicerce: pedregulho.",
  "carvalho escuro vem da floresta escura; lã vem das ovelhas", "tijolos de pedra com alguns rachados e musgosos."),
 ("deserto", "Oásis do Deserto", "areia, creme e laranja", "minecraft:smooth_sandstone",
  "smooth_sandstone cut_sandstone acacia_planks orange_terracotta",
  "Parede: arenito liso. Faixas: arenito cortado. Portas e vigas: acácia. Detalhe: terracota laranja.",
  "areia no deserto, acácia na savana, argila em rios; tinja a terracota", "arenito liso com arenito comum."),
 ("neve", "Refúgio Nórdico", "branco, azul frio e abeto", "minecraft:spruce_log",
  "stripped_spruce_log spruce_planks stone snow_block",
  "Vigas: abeto descascado. Parede: tábuas de abeto. Base: pedra lisa de fundição. Toques de neve no telhado.",
  "taiga e biomas nevados; pedra sai da fornalha", "pedra com andesito."),
 ("mediterraneo", "Costa Mediterrânea", "branco, azul e terracota", "minecraft:white_terracotta",
  "white_concrete blue_terracotta bricks oak_planks",
  "Parede: concreto branco. Portas e janelas: terracota azul. Telhado: tijolos. Piso: carvalho.",
  "concreto leva areia, cascalho e corante, e endurece na água; tijolos vêm da argila", "concreto branco com um pouco de calcita, se encontrar."),
 ("floresta", "Toca da Floresta", "verde musgo e marrom escuro", "minecraft:mossy_cobblestone",
  "mossy_cobblestone dark_oak_planks oak_log moss_block",
  "Base e paredes baixas: pedregulho musgoso. Parede: carvalho escuro. Pilares: troncos de carvalho. Jardim: bloco de musgo.",
  "pedregulho com vinhas ou musgo; o bloco de musgo aparece em cavernas exuberantes ou com o aldeão errante", "pedregulho comum e musgoso em manchas."),
 ("profundezas", "Salão das Profundezas", "cinza escuro", "minecraft:deepslate_bricks",
  "deepslate_bricks polished_deepslate deepslate_tiles dark_oak_planks",
  "Parede: tijolos de ardósia profunda. Colunas: ardósia polida. Telhado e piso: azulejos. Calor: carvalho escuro.",
  "ardósia profunda em abundância no fundo do mundo", "tijolos normais e rachados."),
 ("moderna", "Casa Moderna", "branco, grafite e vidro", "minecraft:white_concrete",
  "white_concrete gray_concrete glass birch_planks",
  "Volumes: concreto branco. Contraste: concreto cinza. Vãos grandes: vidro. Piso e deck: bétula.",
  "areia, cascalho e corante; bétula em florestas de bétulas", "mantenha lisa: aqui menos mistura é melhor."),
 ("industrial", "Fábrica Industrial", "tijolo, metal e pedra", "minecraft:bricks",
  "bricks polished_andesite iron_bars stripped_dark_oak_log",
  "Parede: tijolos. Base e cantos: andesito polido. Janelas: grades de ferro. Vigas: carvalho escuro descascado.",
  "argila para tijolos; andesito é comum no subsolo", "tijolos com um pouco de granito polido. Combina muito com o Create."),
 ("outono", "Casa de Outono", "terracota, âmbar e barro", "minecraft:mud_bricks",
  "mud_bricks packed_mud spruce_planks orange_terracotta",
  "Parede: tijolos de barro. Reboco: barro compactado. Moldura: abeto. Telhado: terracota laranja.",
  "barro: use um frasco d'água na terra; compacte com trigo", "tijolos de barro com barro compactado."),
 ("jardim", "Pavilhão Oriental", "claro, escuro e vermelho", "minecraft:birch_planks",
  "birch_planks dark_oak_log red_terracotta gravel",
  "Painéis: bétula. Estrutura: troncos de carvalho escuro. Telhado ou portal: terracota vermelha. Jardim: cascalho.",
  "bétula e carvalho escuro; argila e corante vermelho de flores", "cascalho com pedras soltas no jardim."),
 ("claro", "Chalé de Conto", "branco, rosa suave e madeira clara", "minecraft:polished_diorite",
  "polished_diorite pink_terracotta oak_planks stripped_birch_log",
  "Parede: diorito polido. Telhado: terracota rosa. Portas: carvalho. Detalhes: bétula descascada.",
  "diorito é comum no subsolo; corante rosa vem de flores", "diorito polido com um pouco de lã branca."),
 ("pedra_negra", "Forte de Pedra Negra", "preto com toques quentes", "minecraft:polished_blackstone_bricks",
  "polished_blackstone_bricks blackstone smooth_basalt crimson_planks",
  "Parede: tijolos de pedra-negra. Base: pedra-negra. Colunas: basalto liso. Destaque: madeira carmesim.",
  "pede uma ida ao Nether; é a única paleta que exige isso", "pedra-negra com tijolos rachados."),
]
for n, (chave, nome, cores, icone, blocos, uso, onde, mistura) in enumerate(PALETAS):
    Q(f"pal_{chave}", (n % 5) * 1.6 - 3.2, 2 + (n // 5) * 1.8, nome, icone,
      " ".join(f"minecraft:{b}*8" for b in blocos.split()), "",
      [f"Cores: {cores}.", uso, f"Onde conseguir: {onde}.", f"Textura: {mistura}"], "xp:5", opcional=True)
maestria("mestre_paletas", "Paletas", 0, 8, "Olho de Artista", "minecraft:painting",
  " ".join(f"pal_{p[0]}" for p in PALETAS), 3, ["Experimente três estilos diferentes."], "xp:20")

# ====================================================================== MASMORRAS
C("Masmorras", "Mundo", "Masmorras e Ruínas", "minecraft:spawner")

Q("mas_guia", 0, 0, "Antes de Entrar", "minecraft:shield", "check", "",
  ["Há muitas construções novas, várias com inimigos e baús. Elas só aparecem em terreno ainda não gerado.",
   "Como achar: a Bússola do Explorador procura uma estrutura pelo nome e mostra a distância.",
   "Atenção: leve comida, escudo, blocos e uma waystone ou as coordenadas de casa. Confirme quando estiver pronto."], "explorerscompass:explorerscompass", tamanho=1.8, forma="hexagon")
LUGARES = [  # id, coluna, linha, nome, icone, estrutura, texto, dificuldade
 ("acampamento", -4, -1.8, "Acampamento Saqueador", "minecraft:crossbow", "dungeons_arise:illager_campsite", "Um acampamento de illagers: bom primeiro alvo.", 1),
 ("torres", -2.4, -1.8, "Torres dos Bandidos", "minecraft:iron_sword", "dungeons_arise:bandit_towers", "Torres ligadas, ocupadas por bandidos.", 2),
 ("fundicao", -0.8, -1.8, "A Fundição", "minecraft:blast_furnace", "dungeons_arise:foundry", "Uma antiga oficina de metal.", 2),
 ("mosteiro", 0.8, -1.8, "Mosteiro", "minecraft:bell", "dungeons_arise:monastery", "Um mosteiro para explorar sala por sala.", 2),
 ("coliseu", 2.4, -1.8, "Coliseu", "minecraft:golden_helmet", "dungeons_arise:coliseum", "Uma arena enorme. Espere combate.", 3),
 ("kayra", 4, -1.8, "Fortaleza de Kayra", "minecraft:iron_door", "dungeons_arise:keep_kayra", "Uma grande fortaleza, para quem vai preparado.", 3),
 ("palacio", -4, 1.8, "Palácio de Shiraz", "minecraft:gold_block", "dungeons_arise:shiraz_palace", "Um palácio cheio de salas.", 3),
 ("dirigivel", -2.4, 1.8, "Dirigível", "minecraft:white_wool", "dungeons_arise:small_blimp", "Um pequeno dirigível no céu. Pense em como subir.", 2),
 ("farol", -0.8, 1.8, "Farol", "minecraft:lantern", "dungeons_arise:lighthouse", "Um farol na paisagem, ótimo ponto de referência.", 1),
 ("navio", 0.8, 1.8, "Navio Morto-Vivo", "minecraft:skeleton_skull", "dungeons_arise:undead_pirate_ship", "Um navio pirata com tripulação que não descansa.", 3),
 ("peste", 2.4, 1.8, "Asilo da Peste", "minecraft:fermented_spider_eye", "dungeons_arise:plague_asylum", "Um lugar sombrio e perigoso.", 3),
 ("templo", 4, 1.8, "Templo Infestado", "minecraft:cobweb", "dungeons_arise:infested_temple", "Um templo tomado por pragas.", 3),
 ("t_deserto", -2.4, 3.6, "Templo do Deserto Refeito", "minecraft:sandstone", "betterdeserttemples:desert_temple", "Muito maior que o original, com armadilhas.", 2),
 ("t_selva", -0.8, 3.6, "Templo da Selva Refeito", "minecraft:mossy_cobblestone", "betterjungletemples:jungle_temple", "Corredores e armadilhas sob a mata.", 2),
 ("bruxas", 0.8, 3.6, "Cabana da Bruxa", "minecraft:cauldron", "betterwitchhuts:witch_hut", "As cabanas dos pântanos ganharam vida nova.", 1),
 ("ancestral", 2.4, 3.6, "Cidadela do Nether", "minecraft:blackstone", "friendsandfoes:citadel", "Uma cidadela no Nether, ligada ao Wildfire (veja Criaturas).", 3),
]
AVISO = {1: "Perigo: baixo a moderado.", 2: "Perigo: moderado. Leve armadura boa.", 3: "Perigo: alto. Vá equipado ou em grupo."}
for chave, col, lin, nome, icone, estrutura, texto, d in LUGARES:
    Q(f"mas_{chave}", col, lin, nome, icone, f"struct:{estrutura}", "",
      [texto, AVISO[d], "Como: procure pela Bússola do Explorador. A quest completa ao entrar no local."], f"xp:{d * 10}", opcional=True)
maestria("mestre_masmorras", "Masmorras", 6.5, 0, "Desbravador de Ruínas", "minecraft:filled_map",
  " ".join(f"mas_{l[0]}" for l in LUGARES), 5, ["Escolha os lugares que quiser."], "xp:40")

# ====================================================================== CRIATURAS
C("Criaturas", "Mundo", "Criaturas e Chefes", "mowziesmobs:sol_visage")

Q("cri_guia", 0, 0, "Bestiário", "minecraft:writable_book", "check", "",
  ["Criaturas novas se espalham pelo mundo: algumas pacíficas, outras são chefes.",
   "Cada trilha é independente. Dica: o Jade mostra o nome e o mod de quem você está olhando. Confirme para marcar que leu."], tamanho=1.6, forma="hexagon")
CRIATURAS = [  # id, col, lin, nome, icone, tarefa, linhas, xp
 ("couraca", -4, -2, "Cavaleiro de Ferro", "mowziesmobs:wrought_axe", "mowziesmobs:wrought_axe",
  ["O Ferrous Wroughtnaut é um chefe em armadura pesada, numa câmara subterrânea.", "Dica: observe os ataques e acerte quando ele estiver exposto. Ele deixa o machado e o elmo."], 30),
 ("geada", -2.4, -2, "Senhor do Gelo", "mowziesmobs:ice_crystal", "mowziesmobs:ice_crystal",
  ["O Frostmaw dorme em lugares frios e guarda um cristal de gelo.", "Dica: o cristal pode ser roubado enquanto ele dorme, ou tomado depois da luta."], 30),
 ("sol", -0.8, -2, "Pássaro do Sol", "mowziesmobs:sol_visage", "mowziesmobs:sol_visage",
  ["Umvuthi é o líder do povo mascarado, num bosque próprio.", "Dica: usando uma máscara deles, dá para entrar disfarçado no bosque."], 35),
 ("naga", 0.8, -2, "Naga", "mowziesmobs:naga_fang", "mowziesmobs:naga_fang",
  ["Uma serpente voadora que cospe veneno.", "Como: derrote uma e recolha a presa. Leve arco."], 15),
 ("lampiao", 2.4, -2, "Lampiões Vivos", "mowziesmobs:glowing_jelly", "mowziesmobs:glowing_jelly",
  ["Criaturas luminosas que deixam uma geleia brilhante."], 10),
 ("mascara", 4, -2, "Máscara Misteriosa", "mowziesmobs:umvuthana_mask_fury", "check",
  ["Os Umvuthana são guerreiros mascarados. Cada tipo pode deixar a própria máscara.", "Confirme quando conseguir uma."], 12),
 ("grottol", -4, 2, "Cristal que Foge", "minecraft:diamond", "check",
  ["O Grottol é um ser de pedra e cristal que tenta fugir.", "Dica: a picareta usada no golpe muda a recompensa: experimente Fortuna ou Toque de Seda. Confirme quando pegar um."], 15),
 ("caranguejo", -2.4, 2, "Garra de Caranguejo", "friendsandfoes:crab_claw", "friendsandfoes:crab_claw",
  ["Caranguejos vivem em praias e manguezais."], 8),
 ("pinguim", -0.8, 2, "Pinguins", "friendsandfoes:penguin_feather", "friendsandfoes:penguin_feather",
  ["Vivem em praias nevadas e costas pedregosas."], 8),
 ("craca", 0.8, 2, "Monstro das Profundezas", "friendsandfoes:barnacle_tooth", "friendsandfoes:barnacle_tooth",
  ["O Barnacle espreita nos oceanos.", "Atenção: lutar dentro d'água é difícil. Prepare respiração e armadura."], 20),
 ("gelomago", 2.4, 2, "Mago do Gelo", "friendsandfoes:totem_of_freezing", "friendsandfoes:totem_of_freezing",
  ["O Iceologer vive em cabanas em biomas nevados e deixa um totem de congelamento.", "Dica: o totem age quando sua vida cai abaixo da metade."], 20),
 ("ilusionista", 4, 2, "Mago das Ilusões", "friendsandfoes:totem_of_illusion", "friendsandfoes:totem_of_illusion",
  ["O Illusioner se esconde na taiga e cria cópias de si.", "Dica: o totem dele age quando sua vida cai abaixo da metade."], 20),
 ("wildfire", 5.6, 2, "Fogo Selvagem", "friendsandfoes:wildfire_crown_fragment", "friendsandfoes:wildfire_crown_fragment",
  ["O Wildfire é um inimigo forte ligado às cidadelas do Nether e deixa fragmentos de uma coroa."], 25),
]
for chave, col, lin, nome, icone, tarefa_, linhas, xp in CRIATURAS:
    Q(f"cri_{chave}", col, lin, nome, icone, tarefa_, "", linhas, f"xp:{xp}", opcional=True)
# o mundo abaixo
Q("cri_cidade", -2, 4.5, "Cidade Ancestral", "minecraft:sculk_catalyst", "struct:minecraft:ancient_city", "",
  ["O caminho para o outro lado começa numa cidade ancestral, no Abismo Escuro.",
   "Atenção: faça silêncio. Agache e evite acordar o Warden até estar pronto."], "xp:20")
Q("cri_coracao", 0, 4.5, "Coração das Profundezas", "deeperdarker:heart_of_the_deep", "deeperdarker:heart_of_the_deep", "cri_cidade",
  ["O Warden guarda um coração.", "Como: derrote o Warden e recolha o item.", "Atenção: é uma das lutas mais perigosas do jogo."], "xp:40")
Q("cri_outrolado", 2, 4.5, "O Outro Lado", "deeperdarker:reinforced_echo_shard", "dim:deeperdarker:otherside", "cri_coracao",
  ["Abaixo da rocha-matriz há uma dimensão inteira.", "Como: use o coração na moldura do portal da cidade ancestral e atravesse.",
   "Dica: lá há biomas, templos e criaturas de sculk. Marque o caminho de volta."], "xp:40", forma="hexagon", tamanho=1.6)
Q("cri_resonarium", 4, 4.5, "Ressonário", "deeperdarker:resonarium", "deeperdarker:resonarium*4", "",
  ["Um material do outro lado, base de equipamentos próprios.", "Como: as criaturas Sludge o deixam."], "xp:20", opcional=True)
maestria("mestre_criaturas", "Criaturas", 7.5, 0, "Caçador de Lendas", "mowziesmobs:wrought_helmet",
  " ".join(f"cri_{c[0]}" for c in CRIATURAS) + " cri_outrolado", 5, ["Chefes ou curiosidades: você escolhe."], "xp:40")
