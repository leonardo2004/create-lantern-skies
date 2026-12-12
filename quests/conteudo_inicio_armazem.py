# ====================================================================== INICIO: visao geral e essencial
em("Inicio")
v = QUESTS["inicio_boas_vindas"]
v.update(titulo="Bem-vindo ao Modpack", tamanho=2.2, forma="hexagon", linhas=[
  "",
  "",
  "",
  ""])

PASSEIO = [  # id, titulo, icone, linhas
 ("tecnologia", "Caminho: Tecnologia", "create:cogwheel",
  ["",
   "",
   "Onde ler: grupo Tecnologia. Comece por Create: Fundamentos."]),
 ("magia", "Caminho: Magia", "ars_nouveau:novice_spell_book",
  ["",
   "",
   "Onde ler: grupo Magia."]),
 ("lanternas", "Caminho: Lanternas", "createlanterns:power_ring",
  ["",
   "",
   "Onde ler: grupo Lanternas. Comece por O Chamado."]),
 ("espaco", "", "rocketnautics:rocket_thruster",
  ["",
   "",
   ""]),
 ("exploracao", "", "minecraft:compass",
  ["",
   "",
   ""]),
 ("construcao", "", "constructionwand:iron_wand",
  ["",
   ""]),
 ("armazenamento", "Base: Armazenamento", "sophisticatedstorage:chest",
  ["",
   ""]),
 ("cozinha", "", "farmersdelight:cooking_pot",
  ["",
   ""]),
]
for n, (chave, titulo, icone, linhas) in enumerate(PASSEIO):
    Q(f"inicio_tour_{chave}", -2.5, -3.5 + n, titulo, icone, "check", "inicio_boas_vindas", linhas, "xp:2", opcional=True)
Q("inicio_rumo", -4.5, 0, "Where Are You Heading?", "minecraft:map", "check", " ".join(f"inicio_tour_{p[0]}" for p in PASSEIO),
  [],
  "escolha:minecraft:iron_ingot*8|minecraft:book*6|minecraft:cooked_beef*12", dep_min=3, tamanho=1.6, forma="gear", opcional=True)

Q("inicio_livro", 0, -2.2, "How to Read This Book", "minecraft:writable_book", "check", "inicio_boas_vindas",
  [])
Q("inicio_primeiros_passos", 0, 2.2, "First Night", "minecraft:crafting_table", "minecraft:crafting_table minecraft:furnace minecraft:chest", "inicio_boas_vindas",
  [], "minecraft:bread*8")
Q("inicio_teclas", 1, 2.8, "Important Keys", "minecraft:oak_button", "check", "inicio_boas_vindas",
  [])
Q("inicio_desempenho", 2, 2.8, "Performance and Shaders", "minecraft:redstone_lamp", "check", "inicio_teclas",
  [])
Q("inicio_viagem", 2, 0, "Fast Travel", "waystones:waystone", "check", "inicio_ultimine",
  [])

# ====================================================================== ARMAZENAMENTO
em("Armazenamento")
QUESTS["arm_organizar"]["pos"] = (0, -2)
Q("arm_guia", -2.5, 2, "What Goes Where?", "minecraft:oak_sign", "check", "",
  [], "xp:3", tamanho=1.6, forma="hexagon")

# mochilas
Q("arm_mochila_pilha", 2, -0.7, "Bigger Stacks", "sophisticatedbackpacks:stack_upgrade_tier_1", "sophisticatedbackpacks:stack_upgrade_tier_1", "arm_mochila_up",
  [], "xp:5", opcional=True)
Q("arm_mochila_ima", 2, 0.5, "Magnet", "sophisticatedbackpacks:magnet_upgrade", "sophisticatedbackpacks:magnet_upgrade", "arm_mochila_up",
  [], "xp:5", opcional=True)
Q("arm_mochila_despejo", 3, 0, "Deposit and Restock", "sophisticatedbackpacks:deposit_upgrade", "sophisticatedbackpacks:deposit_upgrade sophisticatedbackpacks:restock_upgrade", "arm_mochila_up",
  [], "xp:8", opcional=True)
Q("arm_mochila_ferro", 2, 1.2, "Reinforced Backpack", "sophisticatedbackpacks:iron_backpack", "sophisticatedbackpacks:iron_backpack", "arm_mochila",
  [], "xp:5", opcional=True)

# sophisticated storage (linhas 6.5 a 8.5)
Q("arm_soph_bau", 0, 7, "Better Chests and Barrels", "sophisticatedstorage:chest", "sophisticatedstorage:chest", "",
  [], "xp:5")
Q("arm_soph_nivel", 1, 6.4, "Tier Up", "sophisticatedstorage:iron_chest", "sophisticatedstorage:iron_chest", "arm_soph_bau",
  [], "xp:8")
Q("arm_soph_up", 1, 7.6, "Chest Filter", "sophisticatedstorage:filter_upgrade", "sophisticatedstorage:upgrade_base sophisticatedstorage:filter_upgrade", "arm_soph_bau",
  [], "xp:5")
Q("arm_soph_auto", 2, 8.2, "Transferring Chest", "sophisticatedstorage:hopper_upgrade", "sophisticatedstorage:hopper_upgrade", "arm_soph_up",
  [], "xp:8", opcional=True)
Q("arm_soph_compactar", 3, 7.6, "Auto Compacting", "sophisticatedstorage:compacting_upgrade", "sophisticatedstorage:compacting_upgrade", "arm_soph_up",
  [], "xp:8", opcional=True)
Q("arm_soph_controle", 2, 6.4, "Storage Controller", "sophisticatedstorage:controller", "sophisticatedstorage:controller sophisticatedstorage:storage_tool", "arm_soph_nivel",
  [], "xp:10")
Q("arm_soph_elo", 3, 6.4, "Remote Link", "sophisticatedstorage:storage_link", "sophisticatedstorage:storage_link", "arm_soph_controle",
  [], "xp:8", opcional=True)
Q("arm_soph_fita", 4, 6.4, "Moving House", "sophisticatedstorage:packing_tape", "sophisticatedstorage:packing_tape", "arm_soph_bau",
  [], "xp:5", opcional=True)

# tom's storage
Q("arm_toms_cabos", 3, 2, "Distant Chests", "toms_storage:inventory_cable_connector", "toms_storage:inventory_cable_connector toms_storage:inventory_cable*8", "arm_conector",
  [], "xp:5")
Q("arm_toms_config", 4, 2, "Priorities and Filters", "toms_storage:inventory_configurator", "toms_storage:inventory_configurator", "arm_toms_cabos",
  [], "xp:8", opcional=True)
Q("arm_toms_semfio", 3, 3, "Pocket Terminal", "toms_storage:wireless_terminal", "toms_storage:wireless_terminal", "arm_fabricar",
  [], "xp:8", opcional=True)
Q("arm_toms_alerta", 4, 3, "Stock Alarm", "toms_storage:level_emitter", "toms_storage:level_emitter", "arm_conector",
  [], "xp:8", opcional=True)

# gavetas
Q("arm_gaveta_config", 3, 4, "Lock and Display", "functionalstorage:configuration_tool", "functionalstorage:configuration_tool", "inicio_gavetas",
  [], "xp:5", opcional=True)
Q("arm_gaveta_automacao", 3, 5, "Active Drawers", "functionalstorage:pusher_upgrade", "functionalstorage:puller_upgrade functionalstorage:pusher_upgrade", "arm_melhorias",
  [], "xp:8", opcional=True)

maestria("arm_mestre", "Armazenamento", 6, 3, "Tudo no Lugar", "sophisticatedstorage:diamond_chest",
  "arm_mochila_up arm_soph_controle arm_fabricar arm_ligar arm_toms_cabos arm_compactar arm_mochila_despejo", 3,
  [""], "xp:20")

# ====================================================================== LOGISTICA: CREATE E ARS
C("Logistica", "Comeco", "Logistics: Create and Ars", "create:packager")

def trilha(prefixo, lin, passos):
    for p in passos:
        qid, col, dl, titulo, icone, tarefas, deps, linhas = p
        Q(prefixo + qid, col, lin + dl, titulo, icone, tarefas, " ".join(d if d.startswith("log_") else prefixo + d for d in deps.split()), linhas, "xp:6", opcional=True)

Q("log_guia", -2.5, 2, "Stock on the Move", "create:package_frogport", "check", "",
  [], "xp:3", tamanho=1.6, forma="hexagon")

# Create: base
trilha("log_c_", 0, [
 ("cofre", 0, 0, "", "create:item_vault", "create:item_vault*8", "",
  ["",
   ""]),
 ("funil", 1, 0, "", "create:andesite_funnel", "create:andesite_funnel*2 create:chute*2", "cofre",
  [""]),
 ("latao", 2, 0, "Funil Seletivo", "create:brass_funnel", "create:brass_funnel create:filter", "funil",
  ["", ""]),
 ("tunel", 3, 0, "Separador em Esteiras", "create:brass_tunnel", "create:brass_tunnel*2", "latao",
  ["", ""]),
 ("monitor", 2, 1, "Medir o Estoque", "create:stockpile_switch", "create:stockpile_switch create:content_observer", "cofre",
  [""]),
 ("movel", 3, 1, "Carga em Movimento", "create:portable_storage_interface", "create:portable_storage_interface*2", "funil",
  [""]),
])
# Create: pacotes e pedidos
trilha("log_p_", 3, [
 ("embalar", 0, 0, "Empacotar", "create:packager", "create:packager*2", "",
  ["",
   ""]),
 ("endereco", 1, 0, "", "create:package_filter", "create:package_filter", "embalar",
  [""]),
 ("correntes", 2, 0, "", "create:package_frogport", "create:chain_conveyor*2 create:package_frogport*2", "embalar",
  ["",
   ""]),
 ("correio", 3, 0, "", "create:white_postbox", "create:white_postbox", "endereco",
  [""]),
 ("rede", 1, 1, "", "create:stock_link", "create:stock_link*2", "embalar",
  ["",
   ""]),
 ("balcao", 2, 1, "", "create:stock_ticker", "create:stock_ticker", "rede",
  ["", ""]),
 ("reembalar", 3, 1, "Pedido Inteiro", "create:repackager", "create:repackager", "balcao",
  [""]),
 ("pulso", 3, 2, "Pedido por Redstone", "create:redstone_requester", "create:redstone_requester", "balcao",
  [""]),
 ("medidor", 4, 1, "", "create:factory_gauge", "create:factory_gauge*2", "balcao",
  ["",
   ""]),
 ("loja", 2, 2, "", "create:white_table_cloth", "create:white_table_cloth", "balcao",
  [""]),
])
# Ars Nouveau
trilha("log_a_", 7, [
 ("atril", 0, 0, "Atril: Primeiros Passos", "ars_nouveau:storage_lectern", "ars_nouveau:storage_lectern", "",
  ["", ""]),
 ("varinha", 1, 0, "", "ars_nouveau:dominion_wand", "ars_nouveau:dominion_wand", "atril",
  [""]),
 ("bookwyrm", 2, 0, "", "ars_nouveau:bookwyrm_charm", "ars_nouveau:bookwyrm_charm", "varinha",
  ["", ""]),
 ("repositorio", 1, 1, "", "ars_nouveau:repository", "ars_nouveau:repository*4", "atril",
  ["", ""]),
 ("catalogo", 2, 1, "", "ars_nouveau:repository_controller", "ars_nouveau:repository_controller", "repositorio",
  ["", ""]),
 ("carregador", 0, 2, "Carregador Vivo", "ars_nouveau:starbuncle_charm", "ars_nouveau:starbuncle_charm", "",
  ["",
   ""]),
 ("listas", 1, 2, "", "ars_nouveau:allow_scroll", "ars_nouveau:allow_scroll ars_nouveau:deny_scroll", "carregador",
  ["", ""]),
 ("imitar", 2, 2, "", "ars_nouveau:mimic_scroll", "ars_nouveau:mimic_scroll", "listas",
  [""]),
 ("vigia", 3, 0, "", "ars_nouveau:scryers_oculus", "ars_nouveau:scryers_oculus", "atril",
  [""]),
])
# Integracoes
trilha("log_i_", 11, [
 ("roda", 0, 0, "", "ars_creo:starbuncle_wheel", "ars_creo:starbuncle_wheel", "log_a_carregador",
  ["", ""]),
 ("painel", 1, 0, "Source no Painel", "create:display_link", "create:display_link create:display_board*2", "",
  [""]),
 ("pocoes", 2, 0, "", "create:fluid_tank", "create:fluid_tank*2 create:fluid_pipe*4", "",
  [""]),
])
Q("log_i_ponte", 0, 12.2, "Bridging the Stores", "create:andesite_funnel", "check", "log_c_funil log_a_carregador",
  [], "xp:15", dep_um=False)
Q("log_i_terminal", 1.5, 12.2, "One Search for Everything", "toms_storage:storage_terminal", "check", "",
  [], "xp:10", opcional=True)
Q("log_i_central", 3, 12.2, "Warehouse on Order", "create:stock_link", "check", "log_p_balcao",
  [], "xp:15", opcional=True)
maestria("log_mestre", "Logistica", 7, 4, "", "create:factory_gauge",
  "log_c_tunel log_c_movel log_p_correntes log_p_balcao log_p_medidor log_a_bookwyrm log_a_catalogo log_a_imitar log_i_roda log_i_ponte", 4,
  [""], "xp:30")
