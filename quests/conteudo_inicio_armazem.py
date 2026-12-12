# ====================================================================== INICIO: visao geral e essencial
em("Inicio")
v = QUESTS["inicio_boas_vindas"]
v.update(titulo="Bem-vindo ao Modpack", tamanho=2.2, forma="hexagon", linhas=[
  "Este modpack gira em torno do Create, das aeronaves (Create Aeronautics) e dos anéis do Create: Lanterns. Em volta deles há magia, fábricas, viagem espacial, exploração e construção.",
  "A progressão é livre: nenhum caminho trava outro. Misture, troque de rumo e ignore o que não quiser.",
  "Como: à esquerda há um passeio rápido por cada caminho; à direita, o essencial para começar; mais à direita, os troféus que levam à Lenda dos Céus.",
  "Confirme a tarefa e escolha um kit inicial."])

PASSEIO = [  # id, titulo, icone, linhas
 ("tecnologia", "Caminho: Tecnologia", "create:cogwheel",
  ["Create: máquinas que giram e se veem funcionando. Oritech: fábrica elétrica de alta tecnologia. Modern Foundry (Tinkers): ferramentas montadas por peças.",
   "Aeronáutica: monte navios voadores e veículos com física.",
   "Onde ler: grupo Tecnologia. Comece por Create: Fundamentos."]),
 ("magia", "Caminho: Magia", "ars_nouveau:novice_spell_book",
  ["Ars Nouveau: você monta os próprios feitiços e automatiza com criaturas mágicas. Iron's Spells: grimórios e combate. Thaumaturge: pesquisa de aspectos, essências e infusão.",
   "Dica: eles não dependem um do outro. Escolha o estilo que mais combina.",
   "Onde ler: grupo Magia."]),
 ("lanternas", "Caminho: Lanternas", "createlanterns:power_ring",
  ["Anéis de poder das tropas das HQs, cada cor ligada a uma emoção. O anel escolhe quem demonstra essa emoção.",
   "Voe, crie construções de luz, recarregue na lanterna e combine cores: o azul fortalece o verde.",
   "Onde ler: grupo Lanternas. Comece por O Chamado."]),
 ("espaco", "Caminho: Espaço", "rocketnautics:rocket_thruster",
  ["Com o Create Cosmonautics, naves montadas por você sobem de verdade até o espaço. Lá estão a Lua e os mundos das tropas, como Oa.",
   "Atenção: o mod está em beta. Faça cópia do mundo antes de viajar.",
   "Onde ler: grupo Espaço."]),
 ("exploracao", "Caminho: Exploração", "minecraft:compass",
  ["Novos biomas (Terralith), masmorras, vilas, criaturas, chefes e uma dimensão sob a rocha-matriz.",
   "Dica: a Bússola da Natureza acha biomas; a do Explorador acha estruturas. Waystones ligam seus pontos de viagem.",
   "Onde ler: grupo Mundo e Exploração."]),
 ("construcao", "Caminho: Construção", "constructionwand:iron_wand",
  ["Móveis, telhados, janelas, pontes e blocos decorativos, além de formas prontas, espelho, randomizador e projetos em holograma.",
   "Onde ler: grupo Construção. A aba Paletas de Blocos sugere combinações fáceis."]),
 ("armazenamento", "Base: Armazenamento", "sophisticatedstorage:chest",
  ["Todo caminho junta muita coisa. Há quatro soluções: mochilas, baús melhorados, gavetas e redes com terminal de busca. O Create e o Ars Nouveau também têm logística própria.",
   "Onde ler: os capítulos Armazenamento e Logística: Create e Ars, neste grupo."]),
 ("cozinha", "Base: Comida e Fazenda", "farmersdelight:cooking_pot",
  ["O Farmer's Delight traz pratos que ajudam em expedições e lutas. O Create pode automatizar colheitas e cozinha.",
   "Onde ler: capítulo Cozinha e Fazenda."]),
]
for n, (chave, titulo, icone, linhas) in enumerate(PASSEIO):
    Q(f"inicio_tour_{chave}", -2.5, -3.5 + n, titulo, icone, "check", "inicio_boas_vindas", linhas, "xp:2", opcional=True)
Q("inicio_rumo", -4.5, 0, "Qual é o Seu Rumo?", "minecraft:map", "check", " ".join(f"inicio_tour_{p[0]}" for p in PASSEIO),
  ["Leia ao menos 3 apresentações, quaisquer. Depois escolha uma para começar; você pode mudar quando quiser."],
  "escolha:minecraft:iron_ingot*8|minecraft:book*6|minecraft:cooked_beef*12", dep_min=3, tamanho=1.6, forma="gear", opcional=True)

Q("inicio_livro", 0, -2.2, "Como Ler Este Livro", "minecraft:writable_book", "check", "inicio_boas_vindas",
  ["O livro abre pelo botão no inventário. Os grupos ficam à esquerda; setas mostram o que vem antes.",
   "Quests de confirmação são marcadas por você. Quests de item completam quando você tem o item, e ele não é consumido.",
   "Engrenagens são objetivos por escolha: basta completar a quantidade pedida. Resgate as recompensas em cada quest."])
Q("inicio_primeiros_passos", 0, 2.2, "Primeira Noite", "minecraft:crafting_table", "minecraft:crafting_table minecraft:furnace minecraft:chest", "inicio_boas_vindas",
  ["Antes de qualquer caminho: madeira, comida, um abrigo, ferramentas de pedra e um baú.",
   "Dica: uma mochila e um saco de dormir cedo mudam muito a exploração. Cobre, zinco e andesito abrem o Create."], "minecraft:bread*8")
Q("inicio_teclas", 1, 2.8, "Teclas Importantes", "minecraft:oak_button", "check", "inicio_boas_vindas",
  ["B abre a mochila. M abre o mapa. Insert marca um lugar e End reivindica terreno. W segurado sobre um item abre o Ponder do Create. Z dá zoom.",
   "N usa o poder do anel e H cria o traje. F9 liga ou desliga shaders e O escolhe o pacote.",
   "Se uma tecla não responder, veja em Opções, Controles; há uma busca por nome."])
Q("inicio_desempenho", 2, 2.8, "Desempenho e Shaders", "minecraft:redstone_lamp", "check", "inicio_teclas",
  ["O pack já vem com mods de otimização. Shaders custam bastante em vídeo integrado.",
   "Se travar: desligue o shader (F9) e reduza a distância de renderização antes de mexer em outras opções.",
   "Dica: terreno novo é o momento mais pesado. Explore com calma."])
Q("inicio_viagem", 2, 0, "Viagem Rápida", "waystones:waystone", "check", "inicio_ultimine",
  ["Waystones são marcos de teleporte. Toque nos que encontrar para ativá-los, ou construa um na sua base.",
   "Como: há detalhes no capítulo Explorador. Confirme depois de ativar o primeiro."])

# ====================================================================== ARMAZENAMENTO
em("Armazenamento")
QUESTS["arm_organizar"]["pos"] = (0, -2)
Q("arm_guia", -2.5, 2, "Qual Guardar Onde?", "minecraft:oak_sign", "check", "",
  ["Mochila: leva coisas com você. Baús e barris do Sophisticated Storage: guardam mais e aceitam melhorias.",
   "Gavetas: enorme quantidade de poucos itens, como minérios. Tom's Storage: uma tela com busca sobre vários inventários.",
   "Para mover itens entre prédios e automatizar estoques, veja o capítulo Logística: Create e Ars.",
   "Dica: comece simples. Cada trilha deste capítulo é independente."], "xp:3", tamanho=1.6, forma="hexagon")

# mochilas
Q("arm_mochila_pilha", 2, -0.7, "Pilhas Maiores", "sophisticatedbackpacks:stack_upgrade_tier_1", "sophisticatedbackpacks:stack_upgrade_tier_1", "arm_mochila_up",
  ["A melhoria de pilha multiplica quanto cabe em cada espaço da mochila.", "Como: veja no EMI; há níveis maiores."], "xp:5", opcional=True)
Q("arm_mochila_ima", 2, 0.5, "Ímã", "sophisticatedbackpacks:magnet_upgrade", "sophisticatedbackpacks:magnet_upgrade", "arm_mochila_up",
  ["Puxa itens próximos para dentro da mochila.", "Dica: abra a aba da melhoria para ligar, desligar e filtrar."], "xp:5", opcional=True)
Q("arm_mochila_despejo", 3, 0, "Descarregar e Repor", "sophisticatedbackpacks:deposit_upgrade", "sophisticatedbackpacks:deposit_upgrade sophisticatedbackpacks:restock_upgrade", "arm_mochila_up",
  ["Agache e clique com o direito num baú: a melhoria de depósito despeja nele, e a de reposição puxa dele para a mochila.",
   "Dica: use filtros para não esvaziar o que você quer levar."], "xp:8", opcional=True)
Q("arm_mochila_ferro", 2, 1.2, "Mochila Reforçada", "sophisticatedbackpacks:iron_backpack", "sophisticatedbackpacks:iron_backpack", "arm_mochila",
  ["Melhorar o material dá mais espaços de item e de melhoria.", "Como: veja no EMI a receita a partir da mochila que você já tem."], "xp:5", opcional=True)

# sophisticated storage (linhas 6.5 a 8.5)
Q("arm_soph_bau", 0, 7, "Baús e Barris Melhorados", "sophisticatedstorage:chest", "sophisticatedstorage:chest", "",
  ["O Sophisticated Storage traz baús, barris e caixas shulker que aceitam melhorias como as das mochilas.",
   "Dica: barris continuam abrindo com blocos em cima, ótimos para paredes de estoque."], "xp:5")
Q("arm_soph_nivel", 1, 6.4, "Subir de Nível", "sophisticatedstorage:iron_chest", "sophisticatedstorage:iron_chest", "arm_soph_bau",
  ["Cobre, ferro, ouro, diamante e netherita aumentam o espaço.", "Como: há melhorias de nível que funcionam no baú já colocado, sem esvaziá-lo. Veja no EMI."], "xp:8")
Q("arm_soph_up", 1, 7.6, "Filtro no Baú", "sophisticatedstorage:filter_upgrade", "sophisticatedstorage:upgrade_base sophisticatedstorage:filter_upgrade", "arm_soph_bau",
  ["A melhoria de filtro controla o que canos e funis podem colocar ou tirar.", "Como: coloque a melhoria na área própria da tela do baú."], "xp:5")
Q("arm_soph_auto", 2, 8.2, "Baú que Transfere", "sophisticatedstorage:hopper_upgrade", "sophisticatedstorage:hopper_upgrade", "arm_soph_up",
  ["Puxa do bloco de cima e empurra para o de baixo. A versão avançada permite escolher os lados."], "xp:8", opcional=True)
Q("arm_soph_compactar", 3, 7.6, "Compactar Sozinho", "sophisticatedstorage:compacting_upgrade", "sophisticatedstorage:compacting_upgrade", "arm_soph_up",
  ["Transforma itens nas versões compactas. A comum usa receitas 2 por 2; a avançada também 3 por 3."], "xp:8", opcional=True)
Q("arm_soph_controle", 2, 6.4, "Controlador de Baús", "sophisticatedstorage:controller", "sophisticatedstorage:controller sophisticatedstorage:storage_tool", "arm_soph_nivel",
  ["O controlador forma um conjunto com os armazenamentos conectados. Canos e funis passam a depositar tudo por um só bloco.",
   "Como: encoste os baús uns nos outros e no controlador. A ferramenta de armazenamento liga e trava; agache e role para trocar o modo."], "xp:10")
Q("arm_soph_elo", 3, 6.4, "Elo à Distância", "sophisticatedstorage:storage_link", "sophisticatedstorage:storage_link", "arm_soph_controle",
  ["Leva ao controlador um grupo de baús separado.", "Como: use a ferramenta de armazenamento para ligar o elo ao controlador."], "xp:8", opcional=True)
Q("arm_soph_fita", 4, 6.4, "Mudança de Casa", "sophisticatedstorage:packing_tape", "sophisticatedstorage:packing_tape", "arm_soph_bau",
  ["A fita de embalagem fecha um armazenamento para você carregá-lo sem despejar o conteúdo."], "xp:5", opcional=True)

# tom's storage
Q("arm_toms_cabos", 3, 2, "Baús Distantes", "toms_storage:inventory_cable_connector", "toms_storage:inventory_cable_connector toms_storage:inventory_cable*8", "arm_conector",
  ["Cabos levam a rede longe; o conector de cabo prende cada inventário à rede.", "Atenção: a rede precisa de um conector de inventário."], "xp:5")
Q("arm_toms_config", 4, 2, "Prioridades e Filtros", "toms_storage:inventory_configurator", "toms_storage:inventory_configurator", "arm_toms_cabos",
  ["O configurador define como cada inventário participa: filtro, prioridade ou ficar de fora da rede."], "xp:8", opcional=True)
Q("arm_toms_semfio", 3, 3, "Terminal no Bolso", "toms_storage:wireless_terminal", "toms_storage:wireless_terminal", "arm_fabricar",
  ["Estende o alcance de uso do terminal. Veja o alcance na descrição do item.",
   "Dica: há uma versão avançada, que se vincula ao terminal ao agachar e clicar. A tecla é Alt com B."], "xp:8", opcional=True)
Q("arm_toms_alerta", 4, 3, "Aviso de Estoque", "toms_storage:level_emitter", "toms_storage:level_emitter", "arm_conector",
  ["Emite redstone quando o estoque fica acima ou abaixo da quantidade escolhida. Ótimo para ligar e desligar fazendas."], "xp:8", opcional=True)

# gavetas
Q("arm_gaveta_config", 3, 4, "Travar e Mostrar", "functionalstorage:configuration_tool", "functionalstorage:configuration_tool", "inicio_gavetas",
  ["Com esta ferramenta você trava a gaveta, para guardar o item mesmo vazia, e escolhe o que aparece na frente.",
   "Como: agache e clique no ar para trocar o modo; clique na gaveta para aplicar."], "xp:5", opcional=True)
Q("arm_gaveta_automacao", 3, 5, "Gavetas Ativas", "functionalstorage:pusher_upgrade", "functionalstorage:puller_upgrade functionalstorage:pusher_upgrade", "arm_melhorias",
  ["Uma melhoria puxa itens do lado escolhido e a outra empurra. Assim a gaveta alimenta máquinas sem funil."], "xp:8", opcional=True)

maestria("arm_mestre", "Armazenamento", 6, 3, "Tudo no Lugar", "sophisticatedstorage:diamond_chest",
  "arm_mochila_up arm_soph_controle arm_fabricar arm_ligar arm_toms_cabos arm_compactar arm_mochila_despejo", 3,
  ["Monte o sistema do seu jeito: não precisa usar todos."], "xp:20")

# ====================================================================== LOGISTICA: CREATE E ARS
C("Logistica", "Comeco", "Logística: Create e Ars", "create:packager")

def trilha(prefixo, lin, passos):
    for p in passos:
        qid, col, dl, titulo, icone, tarefas, deps, linhas = p
        Q(prefixo + qid, col, lin + dl, titulo, icone, tarefas, " ".join(d if d.startswith("log_") else prefixo + d for d in deps.split()), linhas, "xp:6", opcional=True)

Q("log_guia", -2.5, 2, "Estoque que se Move", "create:package_frogport", "check", "",
  ["Create: logística mecânica, com cofres, funis, pacotes com endereço e pedidos à distância.",
   "Ars Nouveau: um atril que junta inventários e criaturas que carregam itens, sem precisar de rotação.",
   "As trilhas são independentes. A última mostra como juntar os dois com os outros armazenamentos."], "xp:3", tamanho=1.6, forma="hexagon")

# Create: base
trilha("log_c_", 0, [
 ("cofre", 0, 0, "Cofre de Rede", "create:item_vault", "create:item_vault*8", "",
  ["Cofres se unem num grande depósito: base de até 3 por 3 e comprimento de até três vezes a largura.",
   "Atenção: não dá para pôr ou tirar itens com a mão. Use funis, calhas e outros transportadores."]),
 ("funil", 1, 0, "Entrada e Saída", "create:andesite_funnel", "create:andesite_funnel*2 create:chute*2", "cofre",
  ["Funis ligam esteiras e inventários; calhas movem itens na vertical. O funil de andesito retira um item por vez."]),
 ("latao", 2, 0, "Funil Seletivo", "create:brass_funnel", "create:brass_funnel create:filter", "funil",
  ["O funil de latão move pilhas inteiras e deixa escolher a quantidade.", "Como: coloque um item ou um filtro no espaço de filtro para separar."]),
 ("tunel", 3, 0, "Separador em Esteiras", "create:brass_tunnel", "create:brass_tunnel*2", "latao",
  ["Túneis de latão têm filtro em cada saída e dividem os itens entre esteiras.", "Dica: segure W sobre o item para ver os modos de distribuição no Ponder."]),
 ("monitor", 2, 1, "Medir o Estoque", "create:stockpile_switch", "create:stockpile_switch create:content_observer", "cofre",
  ["O interruptor de limite liga e desliga redstone conforme o nível do depósito. O observador inteligente detecta itens específicos."]),
 ("movel", 3, 1, "Carga em Movimento", "create:portable_storage_interface", "create:portable_storage_interface*2", "funil",
  ["Com uma interface na máquina móvel e outra parada, a 1 ou 2 blocos, todos os inventários da máquina ficam acessíveis quando passam."]),
])
# Create: pacotes e pedidos
trilha("log_p_", 3, [
 ("embalar", 0, 0, "Empacotar", "create:packager", "create:packager*2", "",
  ["Preso a um inventário e com um pulso de redstone, o empacotador cria um pacote. Um pacote que entra em outro empacotador é aberto no inventário.",
   "Dica: uma placa no empacotador define o endereço dos pacotes."]),
 ("endereco", 1, 0, "Endereços", "create:package_filter", "create:package_filter", "embalar",
  ["O filtro de pacotes decide o caminho pelo endereço escrito."]),
 ("correntes", 2, 0, "Entregas pela Corrente", "create:package_frogport", "create:chain_conveyor*2 create:package_frogport*2", "embalar",
  ["Ligue dois transportadores com correntes e dê rotação. Cada porto-sapo recebe um endereço; o pacote segue pela rede até o certo.",
   "Como: clique num transportador com o porto-sapo na mão e coloque-o perto. Ele pode ficar sobre um inventário."]),
 ("correio", 3, 0, "Correio de Trem", "create:white_postbox", "create:white_postbox", "endereco",
  ["Caixas postais ligadas a estações enviam e recebem pacotes pelos trens."]),
 ("rede", 1, 1, "Rede de Estoque", "create:stock_link", "create:stock_link*2", "embalar",
  ["Um elo de estoque num empacotador publica aquele inventário na rede.",
   "Como: antes de colocar outro elo, clique com ele num já existente para unir os dois. O sinal não tem limite de distância, mas os pacotes precisam de transporte."]),
 ("balcao", 2, 1, "Balcão de Pedidos", "create:stock_ticker", "create:stock_ticker", "rede",
  ["Peça itens da rede inteira numa tela.", "Como: sente uma criatura na frente do balcão, ou use um queimador de blaze, e fale com ela. Informe o endereço de entrega."]),
 ("reembalar", 3, 1, "Pedido Inteiro", "create:repackager", "create:repackager", "balcao",
  ["Mande os fragmentos de um pedido para um inventário com o reempacotador. Com redstone, ele junta tudo num pacote quando as partes chegam."]),
 ("pulso", 3, 2, "Pedido por Redstone", "create:redstone_requester", "create:redstone_requester", "balcao",
  ["Repete um pedido configurado a cada pulso de redstone."]),
 ("medidor", 4, 1, "Estoque Automático", "create:factory_gauge", "create:factory_gauge*2", "balcao",
  ["Mantém uma quantidade alvo: quando falta, repõe um baú ou envia ingredientes a um endereço de produção.",
   "Atenção: os produtos precisam voltar a um inventário da rede. Siga o Ponder; é a parte mais avançada."]),
 ("loja", 2, 2, "Loja Própria", "create:white_table_cloth", "create:white_table_cloth", "balcao",
  ["Toalhas de mesa exibem produtos à venda por um preço que você escolhe. Útil em servidor."]),
])
# Ars Nouveau
trilha("log_a_", 7, [
 ("atril", 0, 0, "Atril: Primeiros Passos", "ars_nouveau:storage_lectern", "ars_nouveau:storage_lectern", "",
  ["Veja, organize e fabrique usando vários inventários.", "Como: 4 baús e um atril; confira no EMI."]),
 ("varinha", 1, 0, "Varinha de Domínio", "ars_nouveau:dominion_wand", "ars_nouveau:dominion_wand", "atril",
  ["Para ligar um inventário ao atril, use a varinha no inventário e depois no atril. O alcance é de 30 blocos."]),
 ("bookwyrm", 2, 0, "Mais Conexões", "ars_nouveau:bookwyrm_charm", "ars_nouveau:bookwyrm_charm", "varinha",
  ["A quantidade de inventários depende dos Bookwyrms ligados ao atril.", "Como: o amuleto vem do Ritual do Despertar reforçado com livro e pena. Use-o no atril."]),
 ("repositorio", 1, 1, "Repositórios", "ars_nouveau:repository", "ars_nouveau:repository*4", "atril",
  ["Cada um guarda o equivalente a um baú duplo. Se você der um nome, o atril pode usá-lo como aba.", "Como: pedem madeira de arquimago."]),
 ("catalogo", 2, 1, "Catálogo", "ars_nouveau:repository_controller", "ars_nouveau:repository_controller", "repositorio",
  ["Dá acesso a uma cadeia de repositórios ligados e prioriza pilhas já existentes.", "Dica: ligue o catálogo ao atril; o mod recomenda isso para bom desempenho."]),
 ("carregador", 0, 2, "Carregador Vivo", "ars_nouveau:starbuncle_charm", "ars_nouveau:starbuncle_charm", "",
  ["Ofereça uma pepita de ouro a um Starbuncle selvagem para obter o fragmento. O amuleto invoca um que carrega itens.",
   "Como: com a varinha, clique no inventário de origem e depois no Starbuncle; para o destino, clique no Starbuncle e depois no inventário."]),
 ("listas", 1, 2, "Listas de Permissão", "ars_nouveau:allow_scroll", "ars_nouveau:allow_scroll ars_nouveau:deny_scroll", "carregador",
  ["Pergaminhos dizem ao Starbuncle o que carregar ou o que ignorar.", "Como: grave itens na mesa de escriba, agachado. Também podem ir numa moldura no inventário."]),
 ("imitar", 2, 2, "Imitar o Conteúdo", "ars_nouveau:mimic_scroll", "ars_nouveau:mimic_scroll", "listas",
  ["Numa moldura no baú, faz os ajudantes inserirem só os itens que já estão ali. É a separação automática mais fácil."]),
 ("vigia", 3, 0, "Olhar à Distância", "ars_nouveau:scryers_oculus", "ars_nouveau:scryers_oculus", "atril",
  ["Permite ver um local marcado com o cristal e um pergaminho de vidência. Útil para conferir uma fazenda ou depósito."]),
])
# Integracoes
trilha("log_i_", 11, [
 ("roda", 0, 0, "Roda de Starbuncle", "ars_creo:starbuncle_wheel", "ars_creo:starbuncle_wheel", "log_a_carregador",
  ["O Ars Creo gera rotação para o Create com um Starbuncle. Um bloco de ouro na frente da roda aumenta a velocidade.", "Como: amuleto de Starbuncle e roda d'água."]),
 ("painel", 1, 0, "Source no Painel", "create:display_link", "create:display_link create:display_board*2", "",
  ["Com o Ars Creo, um elo de exibição mostra no painel do Create quanta Source há num jarro, ou o feitiço de uma torreta."]),
 ("pocoes", 2, 0, "Poções em Canos", "create:fluid_tank", "create:fluid_tank*2 create:fluid_pipe*4", "",
  ["Com o Ars Creo, tanques e canos do Create guardam e transportam poções."]),
])
Q("log_i_ponte", 0, 12.2, "Ponte entre os Depósitos", "create:andesite_funnel", "check", "log_c_funil log_a_carregador",
  ["Projeto: o funil do Create abastece um baú de entrada, e um Starbuncle leva dali para os repositórios do Ars (ou o caminho inverso).",
   "Como: use um baú comum como ponto de troca; os dois lados trabalham com ele.",
   "Teste com poucos itens e confirme quando estiver funcionando."], "xp:15", dep_um=False)
Q("log_i_terminal", 1.5, 12.2, "Uma Busca para Tudo", "toms_storage:storage_terminal", "check", "",
  ["Experimento: ligue um cofre do Create ou um controlador de gavetas ao conector do Tom's Storage, ou ao atril do Ars com a varinha de domínio.",
   "Atenção: essas combinações não foram testadas neste modpack. Use poucos itens primeiro e evite ligar o mesmo inventário por dois caminhos.",
   "Confirme se funcionar."], "xp:10", opcional=True)
Q("log_i_central", 3, 12.2, "Armazém com Pedidos", "create:stock_link", "check", "log_p_balcao",
  ["Projeto: separe um depósito principal, publique-o com empacotador e elo de estoque, e peça itens para a oficina pelo balcão.",
   "Dica: dá para colocar um terminal de busca ou o atril no mesmo depósito para uso manual.",
   "Confirme depois de receber seu primeiro pedido."], "xp:15", opcional=True)
maestria("log_mestre", "Logistica", 7, 4, "Mestre da Logística", "create:factory_gauge",
  "log_c_tunel log_c_movel log_p_correntes log_p_balcao log_p_medidor log_a_bookwyrm log_a_catalogo log_a_imitar log_i_roda log_i_ponte", 4,
  ["Engrenagens, magia ou as duas."], "xp:30")
