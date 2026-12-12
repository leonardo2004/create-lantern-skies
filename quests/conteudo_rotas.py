# Rotas extras, objetivos por escolha ("faca N de M") e quebra das correntes lineares.
def em(cap):
    global atual
    atual = cap
def maestria(qid, cap, col, lin, titulo, icone, opcoes, n, linhas, premio):
    em(cap)
    Q(qid, col, lin, titulo, icone, "check", opcoes,
      [f"Objetivo por escolha: complete {n} das {len(opcoes.split())} quests ligadas aqui, quaisquer.", *linhas],
      premio, dep_min=n, tamanho=1.8, forma="gear", opcional=True)

# ---- trofeus novos: mais caminhos ate a Lenda dos Ceus
em("Inicio")
Q("trofeu_lanterna", 4, 2, "Troféu: Portador", "createlanterns:power_ring", "check",
  "lan_anel", ["Seja escolhido por um anel. Depois confirme aqui."])
Q("trofeu_astronauta", 4, 3, "Troféu: Astronauta", "rocketnautics:rocket_thruster", "check",
  "cs_lua", ["Pouse na Lua. Depois confirme aqui."])
Q("trofeu_chef", 4, -3, "Troféu: Chef", "farmersdelight:cooking_pot", "check",
  "mestre_cozinha", ["Conclua o objetivo Mesa Farta (Cozinha). Depois confirme aqui."])

# ---- Create
em("Engenheiro")
Q("eng_cofre", 6, 2, "Cofre de Itens", "create:item_vault", "create:item_vault*4", "",
  ["Armazenamento em massa que viaja junto em contraptions. Blocos vizinhos formam um cofre maior."], "xp:3")
Q("eng_fazenda", 8, -1, "Fazenda Móvel", "create:mechanical_harvester", "create:mechanical_harvester create:mechanical_plough", "",
  ["Presos a uma estrutura giratória ou móvel, o arado prepara o solo e a colhedeira colhe."], "xp:4")
Q("eng_redstone", 4, 2, "Sinal sem Fio", "create:redstone_link", "create:redstone_link*2", "",
  ["Envia redstone à distância. Os itens colocados nele definem a frequência."], "xp:3")
Q("eng_caixa", 5, 2, "Caixa de Ferramentas", "create:brown_toolbox", "create:brown_toolbox", "",
  ["Guarda materiais e repõe sua barra rápida quando você está por perto."], "xp:3")
Q("eng_extensor", 7, 1, "Braço Longo", "create:extendo_grip", "create:extendo_grip", "",
  ["Aumenta muito o seu alcance. Ótimo para construir."], "xp:3")
Q("eng_conectado", 7, 2, "Create: Connected", "create_connected:brass_gearbox", "create_connected:brass_gearbox", "",
  ["O Connected traz peças de transmissão extras: caixas de engrenagem, embreagens e freios.", "Dica: digite @create_connected no EMI."], "xp:3")
maestria("mestre_create", "Engenheiro", 9, 1, "Oficina Completa", "create:wrench",
  "eng_vento eng_moinho eng_ventilador eng_movimento eng_esteira eng_cofre eng_fazenda eng_redstone", 5,
  ["Não existe ordem certa: monte a oficina que combina com você."], "escolha:create:andesite_alloy*32|create:brass_ingot*8|create:super_glue*1")
maestria("mestre_latao", "Latao", 8, 1, "Fábrica de Verdade", "create:brass_block",
  "eng_precisao lat_braco lat_velocidade lat_rodas lat_vapor lat_trem lat_pedidos", 4,
  ["Vapor, trens ou logística: escolha sua especialidade."], "escolha:create:precision_mechanism*2|create:sturdy_sheet*4|create:track*64")
maestria("mestre_energia", "Industria", 5, 3, "Magnata da Energia", "createaddition:modular_accumulator",
  "ind_bateria ind_motor ind_sonda ind_diesel ind_impressora ind_forja", 3,
  ["Eletricidade, mineração, diesel ou encantamentos: três bastam."], "xp:20")
maestria("mestre_voo", "Aeronautica", 8, 1, "Comandante", "aeronautics:propeller_bearing",
  "aer_altitude aer_velas aer_leme aer_helicoptero aer_navegacao aer_porto eng_rodas aer_tunel", 4,
  ["Dirigível, avião, helicóptero ou veículo de terra: todos contam."], "xp:25")
maestria("mestre_oritech", "OritechAvancado", 9, 2, "Pioneiro", "oritech:flux_gate",
  "ora_ferramentas ora_jetpack ora_exo ora_combustivel ora_forja_frag ora_drones ora_extrator ora_reator ora_ciber", 4,
  ["Equipamento, energia ou mineração: especialize-se."], "xp:30")
maestria("mestre_forja", "Ferreiro", 9, 3, "Artesão", "modernfoundry:tinker_station",
  "fer_modificar fer_molde_ouro fer_ligas fer_bigorna fer_ilhas fer_manyullyn", 4,
  ["Ferramentas, ligas ou exploração de ilhas."], "xp:20")

# ---- Magia
em("Arcanista")
Q("ars_pocoes", 6, 2.5, "Jarra de Poções", "ars_nouveau:potion_jar", "ars_nouveau:potion_jar", "",
  ["Guarda poções em quantidade para usar em máquinas e na wixie."], "xp:4")
Q("ars_portal", 9, 0, "Salto Arcano", "ars_nouveau:warp_scroll", "ars_nouveau:warp_scroll", "",
  ["Um pergaminho guarda um local para voltar a ele ou abrir um portal."], "xp:5")
Q("ars_whirlisprig", 9, 1, "Whirlisprig", "ars_nouveau:whirlisprig_charm", "ars_nouveau:whirlisprig_charm", "",
  ["Um ajudante da natureza que produz recursos a partir das plantas ao redor."], "xp:4")
Q("ars_golem", 9, -1, "Golem de Ametista", "ars_nouveau:amethyst_golem_charm", "ars_nouveau:amethyst_golem_charm", "",
  ["Cuida do cultivo de ametistas por você."], "xp:4")
Q("ars_amuleto", 9, -2, "Amuleto de Mana", "ars_nouveau:amulet_of_mana_regen", "ars_nouveau:amulet_of_mana_regen", "",
  ["Acessório que acelera a recuperação de mana. Vai nos espaços Curios."], "xp:5")
maestria("mestre_ars", "Arcanista", 11, 0, "Círculo Arcano", "ars_nouveau:source_gem",
  "ars_vestes ars_wixie ars_drygmy ars_torre ars_estoque ars_varinha ars_whirlisprig ars_golem ars_pocoes", 4,
  ["Cada mago tem seu estilo: ajudantes, equipamento ou automação."], "escolha:ars_nouveau:source_gem*32|ars_nouveau:magebloom_fiber*16|ars_nouveau:warp_scroll*3")
em("Ferro")
Q("irn_orbe", 6, 0, "Orbe de Aprimoramento", "irons_spellbooks:upgrade_orb", "irons_spellbooks:upgrade_orb", "",
  ["Fortalece equipamentos na bigorna arcana. Há orbes de cada escola."], "xp:6")
Q("irn_anel_mana", 6, -1, "Anel de Mana", "irons_spellbooks:mana_ring", "irons_spellbooks:mana_ring", "",
  ["Mais mana para lançar mais feitiços."], "xp:5", opcional=True)
Q("irn_vestes", 4, 3, "Vestes de Escola", "irons_spellbooks:pyromancer_chestplate", "irons_spellbooks:wandering_magician_chestplate", "",
  ["Vestes mágicas aumentam mana e poder. Comece pela de mago errante e depois escolha uma escola."], "xp:6")
maestria("mestre_ferro", "Ferro", 8, 0, "Colecionador de Feitiços", "irons_spellbooks:scroll_forge",
  "irn_cajado irn_caldeirao arc_bigorna arc_grimorio irn_catacumbas irn_orbe irn_vestes", 3,
  ["Explorar ou fabricar: os dois caminhos levam ao poder."], "xp:20")

# ---- Mundo
em("Explorador")
for n, (qid, titulo, icone, alvo, texto) in enumerate([
  ("exp_posto", "Posto de Saqueadores", "minecraft:crossbow", "struct:minecraft:pillager_outpost", "Torres hostis com capitães. Úteis para quem busca raiva ou coragem."),
  ("exp_mansao", "Mansão da Floresta", "minecraft:dark_oak_log", "struct:minecraft:mansion", "Uma mansão cheia de ilagers e totens."),
  ("exp_bastiao", "Bastião", "minecraft:gilded_blackstone", "struct:minecraft:bastion_remnant", "Ouro, piglins e o molde de netherite. Use uma peça de ouro."),
  ("exp_camaras", "Câmaras do Desafio", "minecraft:trial_key", "struct:minecraft:trial_chambers", "Salas de combate com chaves e cofres."),
  ("exp_fim_cidade", "Cidade do End", "minecraft:purpur_block", "struct:minecraft:end_city", "Shulkers e, às vezes, um navio com élitros."),
]):
    Q(qid, n, 6, titulo, icone, alvo, "", [texto, "Dica: a Bússola do Explorador ajuda a achar."], "xp:10", opcional=True)
maestria("mestre_explorador", "Explorador", 6, 3, "Cartógrafo", "minecraft:filled_map",
  "exp_vila exp_mina exp_masmorra exp_monumento exp_fortaleza_nether exp_antiga exp_posto exp_mansao exp_bastiao exp_camaras exp_fim_cidade", 6,
  ["Visite os lugares que quiser, na ordem que quiser."], "escolha:minecraft:diamond*6|minecraft:totem_of_undying*1|waystones:warp_scroll*8")
em("Arquiteto")
Q("arq_framed", 2, 2.5, "Armazenamento Bonito", "sophisticatedstorage:barrel", "sophisticatedstorage:barrel*4", "",
  ["Barris e baús que aceitam melhorias e mudam de madeira e cor."], "xp:3")
Q("arq_luz", 3, -1, "Iluminação", "minecraft:lantern", "minecraft:lantern*16", "",
  ["Uma boa luz muda a construção. Esconda fontes de luz atrás de lajes e vegetação."], "xp:3")
Q("arq_jardim", 4, -1, "Paisagismo", "minecraft:flowering_azalea", "check", "",
  ["Caminhos, árvores e relevo dão vida à base. Confirme quando terminar um jardim."], "xp:5")
Q("arq_ponte", 4, 1, "Ligando Lugares", "minecraft:stone_brick_wall", "check", "",
  ["Construa uma ponte, uma estrada ou uma linha de trem entre dois pontos. Confirme ao terminar."], "xp:5")
Q("arq_hangar", 4, 0, "Hangar", "create:industrial_iron_block", "check", "",
  ["Faça um abrigo para sua aeronave ou foguete. Confirme ao terminar."], "xp:8")
maestria("mestre_arquiteto", "Arquiteto", 6, 0, "Urbanista", "minecraft:bricks",
  "arq_copycat arq_deco arq_mobilia arq_macaw arq_globo arq_canhao arq_jardim arq_ponte arq_hangar", 5,
  ["Seu estilo, suas escolhas."], "escolha:minecraft:quartz_block*64|create:copper_casing*32|minecraft:sea_lantern*32")
em("Cozinha")
for n, (qid, titulo, item_, texto) in enumerate([
  ("coz_torta", "Torta de Maçã", "farmersdelight:apple_pie", "Uma sobremesa que pode ser colocada na mesa e fatiada."),
  ("coz_ensopado", "Ensopado de Carne", "farmersdelight:beef_stew", "Comida de panela, boa para expedições longas."),
  ("coz_banquete", "Banquete", "farmersdelight:roast_chicken_block", "Um prato grande para dividir com a equipe."),
]):
    Q(qid, n + 1, -1, titulo, item_, item_, "", [texto, "Dica: veja a receita no EMI com a tecla R."], "xp:5", opcional=True)
Q("coz_armario", 0, 2.5, "Despensa", "farmersdelight:oak_cabinet", "farmersdelight:oak_cabinet farmersdelight:wooden_basket", "",
  ["Armários guardam a despensa; o cesto recolhe itens caídos."], "xp:3")
maestria("mestre_cozinha", "Cozinha", 6, 0, "Mesa Farta", "farmersdelight:apple_pie",
  "arq_cozinha coz_fogao coz_composto coz_cultivos coz_torta coz_ensopado coz_banquete coz_automacao", 4,
  ["Plante, cozinhe ou automatize."], "escolha:minecraft:golden_carrot*32|farmersdelight:rich_soil*16|minecraft:golden_apple*8")
maestria("mestre_astronauta", "Cosmos", 7, 0, "Engenheiro Espacial", "rocketnautics:space_helmet",
  "cs_booster cs_vetor cs_rcs cs_estabilizador cs_separador cs_jetpack cs_pernas cs_botas cs_amostras cs_satelite", 4,
  ["Equipe sua nave e você mesmo do seu jeito."], "xp:25")
maestria("mestre_lanternas", "LanternasPoder", 4, 5.5, "Guardião da Luz", "createlanterns:power_battery",
  "lan_voar lan_construtos lan_traje lan_central lan_rifle lan_luva lan_lanterna", 4,
  ["Domine os usos da sua luz."], "xp:30")

# ---- dependencias afrouxadas: so fica o que e mesmo pre-requisito. IDs e tarefas nao mudam.
AJUSTES = {
 "eng_eixos": "eng_andesito", "eng_roda": "eng_eixos", "eng_vento": "eng_eixos", "eng_oculos": "eng_andesito",
 "eng_carcaca": "eng_andesito", "eng_prensa": "eng_carcaca", "eng_moinho": "eng_carcaca", "eng_esteira": "eng_eixos",
 "eng_ventilador": "eng_eixos", "eng_serra": "eng_carcaca", "eng_movimento": "eng_eixos", "eng_aplicador": "eng_carcaca",
 "lat_cobre": "", "lat_quartzo": "", "lat_obsidiana": "", "lat_pacotes": "",
 "ind_conectores": "", "ind_sonda": "", "ind_bomba": "",
 "aer_cola": "", "aer_diagrama": "", "aer_giro": "", "aer_porto": "", "aer_leme": "", "aer_velas": "",
 "ori_aco": "", "ori_cabos": "ori_niquel", "ori_motor": "ori_aco", "ori_triturador": "ori_aco", "ori_fornalha": "ori_aco",
 "ori_nucleos": "", "ori_fundicao": "ori_aco", "ori_logistica": "", "ori_bateria": "", "ori_addons": "ori_nucleos", "ori_biocombustivel": "",
 "ora_duratina": "", "ora_energita": "",
 "fer_bancadas": "", "fer_grout": "", "fer_ilhas": "", "fer_picareta": "fer_bancadas",
 "ars_caderno": "", "arc_ars": "", "ars_imbuir": "", "ars_mesa": "arc_ars", "ars_jarra": "",
 "ars_pedestais": "", "ars_ajudante": "", "ars_torre": "arc_ars", "ars_varinha": "arc_ars", "ars_estoque": "", "ars_magebloom": "",
 "irn_livro": "", "arc_ferro": "", "irn_cajado": "", "irn_tecido": "", "irn_bussola": "", "irn_tinta": "",
 "exp_estruturas": "", "exp_vila": "", "exp_mina": "", "exp_masmorra": "", "exp_monumento": "", "exp_nether": "", "exp_waystone": "",
 "exp_fortaleza_nether": "exp_nether", "exp_antiga": "", "exp_saque": "",
 "arq_copycat": "", "arq_deco": "", "arq_mobilia": "", "arq_macaw": "", "arq_planta": "", "arq_cordas": "", "arq_globo": "",
 "coz_tabua": "", "coz_composto": "", "coz_cultivos": "", "arq_cozinha": "",
 "arm_mochila_up": "arm_mochila", "arm_fabricar": "arm_conector", "arm_melhorias": "", "arm_compactar": "",
 "inicio_conforto": "", "inicio_morte": "",
}
for qid, deps in AJUSTES.items():
    QUESTS[qid]["deps"] = deps.split()
QUESTS["fer_fundicao_grande"]["deps"] = ["fer_grout"]
QUESTS["inicio_lenda"]["deps"] += ["trofeu_lanterna", "trofeu_astronauta", "trofeu_chef"]
QUESTS["inicio_lenda"]["linhas"] = ["Obtenha 2 troféus quaisquer entre os 7, na ordem que quiser.", "Agora construa sua maior aeronave ou parta para as estrelas!"]
