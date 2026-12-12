# Q(id, coluna, linha, titulo, icone, tarefas, depende_de, [linhas], premio="")
# tarefas: "mod:item*qtd"  "check"  "dim:..."  "struct:..."  "adv:..."

# ====================================================================== CREATE: FUNDAMENTOS
C("Engenheiro", "Tecnologia", "Create: Fundamentos", "create:cogwheel")

Q("eng_andesito", 0, 0, "Primeiras Engrenagens", "create:andesite_alloy", "create:andesite_alloy*8", "",
  ["A liga de andesito é a base de quase todo o Create.",
   "Como: andesito + pepitas de ferro ou de zinco, na bancada ou no misturador.",
   "Dica: aperte R sobre um item no EMI para ver a receita e U para ver os usos. Segure W sobre um item do Create para abrir o tutorial animado (Ponder)."])
Q("eng_eixos", 1, 0, "Eixos e Engrenagens", "create:shaft", "create:shaft*8 create:cogwheel*4 create:large_cogwheel*2", "eng_andesito",
  ["Máquinas do Create giram. Eixos levam o giro em linha reta; engrenagens mudam o caminho.",
   "Como: 2 ligas fazem eixos. Eixo + tábua faz engrenagem; mais uma tábua, a grande.",
   "Dica: ligar uma engrenagem grande a uma pequena na diagonal altera a velocidade."])
Q("eng_roda", 2, 0, "Força da Água", "create:water_wheel", "create:water_wheel", "eng_eixos",
  ["Sua primeira fonte de energia mecânica. Não gasta combustível.",
   "Como: tábuas em volta de um eixo. Faça a água correr encostada nas pás.",
   "Dica: toda rede tem um limite de estresse (SU). Se tudo parar, adicione fontes."])
Q("eng_vento", 2, 1, "Moinho de Vento", "create:windmill_bearing", "create:windmill_bearing create:white_sail*8", "eng_roda",
  ["O moinho gera mais força conforme você aumenta as velas.",
   "Como: coloque o mancal, monte as velas na frente dele, cole os blocos soltos e clique com a mão vazia.",
   "Dica: lã também serve de vela."])
Q("eng_oculos", 2, -1, "Ver o Invisível", "create:goggles", "create:goggles create:wrench", "eng_roda",
  ["Óculos mostram velocidade e estresse. A chave inglesa gira e desmonta máquinas.",
   "Como: óculos usam vidro, linha e chapa de ouro. A chave usa chapas de ouro, engrenagem e graveto.",
   "Dica: chapas saem da prensa, então volte aqui depois dela, se precisar."])
Q("eng_carcaca", 3, 0, "A Era do Andesito", "create:andesite_casing", "create:andesite_casing*4", "eng_roda",
  ["Carcaças são o corpo das máquinas.",
   "Como: clique num tronco descascado com liga de andesito na mão."])
Q("eng_prensa", 4, 0, "Linha de Produção", "create:mechanical_press", "create:mechanical_press create:mechanical_mixer", "eng_carcaca",
  ["A prensa faz chapas. O misturador combina ingredientes.",
   "Como: as duas ficam sobre o alvo com um bloco de ar no meio. A prensa usa depósito ou esteira; o misturador usa uma bacia.",
   "Dica: o misturador recebe giro por uma engrenagem encostada ao lado."])
Q("eng_moinho", 3, 1, "Moer é Multiplicar", "create:millstone", "create:millstone", "eng_carcaca",
  ["A pedra de moinho tritura itens e rende subprodutos.",
   "Como: engrenagem, carcaça e pedra. O giro entra por baixo ou pela engrenagem lateral."])
Q("eng_esteira", 5, 1, "Esteiras e Funis", "create:belt_connector", "create:belt_connector create:depot create:andesite_funnel*2", "eng_prensa",
  ["Aqui nasce a automação: itens andam sozinhos entre as máquinas.",
   "Como: faça a correia com alga seca e clique em dois eixos paralelos. Funis tiram e colocam itens em baús.",
   "Dica: a prensa funciona sobre uma esteira em movimento."])
Q("eng_ventilador", 5, -1, "Vento que Processa", "create:encased_fan", "create:encased_fan", "eng_prensa",
  ["O ventilador processa itens soltos no fluxo de ar.",
   "Como: o vento passa por água para lavar, lava para fundir, fogo para defumar ou fogo das almas para assombrar.",
   "Dica: lavar cascalho e minério triturado dá bônus."])
Q("eng_serra", 6, -1, "Serra e Broca", "create:mechanical_saw", "create:mechanical_saw create:mechanical_drill", "eng_prensa",
  ["A serra virada para cima corta itens; deitada, derruba árvores. A broca quebra blocos.",
   "Como: ambas usam carcaça de andesito. A serra pede chapas de ferro."])
Q("eng_movimento", 7, -1, "Máquinas que Andam", "create:mechanical_bearing", "create:mechanical_bearing create:super_glue", "eng_serra",
  ["Mancais e pistões movem estruturas inteiras: fazendas, portas e mineradores.",
   "Como: cole os blocos com a supercola e ligue o giro no mancal.",
   "Dica: chassis arrastam blocos sem precisar colar um por um."])
Q("eng_aplicador", 6, 1, "Mão Mecânica", "create:deployer", "create:deployer", "eng_esteira",
  ["O aplicador usa um item como um jogador usaria. É peça central das montagens em sequência.",
   "Como: precisa de um tubo de elétrons, que usa quartzo rosa polido. Continue na aba de Latão."], "xp:3")

# ====================================================================== CREATE: LATAO, LOGISTICA E TRENS
C("Latao", "Tecnologia", "Create: Latão e Trens", "create:brass_casing")

Q("lat_chama", 0, 0, "Capturar uma Chama", "create:empty_blaze_burner", "create:empty_blaze_burner create:blaze_burner", "",
  ["O queimador de blaze aquece o misturador e as caldeiras.",
   "Como: faça o queimador vazio com chapas de ferro e netherrack. Clique com ele num blaze ou num gerador de blazes.",
   "Dica: alimente com carvão ou lenha. Um bolo de blaze dá superaquecimento."])
Q("eng_latao", 1, 0, "Era do Latão", "create:brass_ingot", "create:brass_ingot*8", "lat_chama",
  ["O latão abre as máquinas avançadas.",
   "Como: cobre + zinco numa bacia com misturador, com um queimador aceso embaixo.",
   "Dica: o zinco é um minério próprio do Create."])
Q("lat_carcaca", 2, 0, "Carcaça de Latão", "create:brass_casing", "create:brass_casing*4", "eng_latao",
  ["Base das máquinas inteligentes.", "Como: clique num tronco descascado com um lingote de latão."])
Q("lat_quartzo", 2, 1, "Quartzo Rosa", "create:polished_rose_quartz", "create:polished_rose_quartz*2 create:electron_tube*2", "eng_latao",
  ["Tubos de elétrons são os circuitos do Create.",
   "Como: quartzo + 8 de redstone, depois lixe com lixa ou use o aplicador. Junte o quartzo polido a uma chapa de ferro."])
Q("eng_precisao", 3, 0, "Mestre Engenheiro", "create:precision_mechanism", "create:precision_mechanism", "lat_carcaca lat_quartzo",
  ["A primeira grande montagem em sequência. Vale para o troféu de Engenheiro.",
   "Como: uma chapa de ouro passa 5 vezes por três aplicadores: engrenagem, engrenagem grande e pepita de ferro.",
   "Atenção: às vezes a peça vira sucata. Monte uma linha em esteira."])
Q("lat_braco", 4, -1, "Braço Mecânico", "create:mechanical_arm", "create:mechanical_arm", "eng_precisao",
  ["O braço move itens entre vários pontos, na ordem que você escolher.",
   "Como: antes de colocar o braço, clique com ele nas entradas e saídas para marcá-las."])
Q("lat_velocidade", 4, 0, "Velocidade Exata", "create:rotation_speed_controller", "create:rotation_speed_controller", "eng_precisao",
  ["Ajusta a rotação para o valor que quiser, sem pilhas de engrenagens.",
   "Como: coloque uma engrenagem grande em cima do controlador."])
Q("lat_fabricador", 4, 1, "Bancada Automática", "create:mechanical_crafter", "create:mechanical_crafter*9", "eng_precisao",
  ["Vários fabricadores formam uma bancada gigante para receitas especiais.",
   "Como: monte a grade no formato da receita e use a chave inglesa para alinhar o caminho dos itens até a saída."])
Q("lat_rodas", 5, 1, "Rodas Trituradoras", "create:crushing_wheel", "create:crushing_wheel*2", "lat_fabricador",
  ["A forma mais rica de processar minérios no Create.",
   "Como: faça-as nos fabricadores. Deixe um vão entre as duas e gire em sentidos opostos, para dentro.",
   "Dica: lave o minério triturado com o ventilador."], "xp:5")
Q("lat_cobre", 1, 2, "A Era do Cobre", "create:fluid_tank", "create:fluid_pipe*4 create:mechanical_pump create:fluid_tank*2", "lat_chama",
  ["Canos, bombas e tanques movem líquidos.",
   "Como: canos usam cobre. A bomba precisa de giro e sua seta indica o sentido."])
Q("lat_bica", 2, 2, "Encher e Esvaziar", "create:spout", "create:spout create:item_drain", "lat_cobre",
  ["A bica enche itens com líquido. O dreno esvazia.",
   "Como: a bica fica dois blocos acima do depósito ou da esteira."])
Q("lat_vapor", 3, 2, "Força do Vapor", "create:steam_engine", "create:steam_engine create:fluid_tank*8", "lat_cobre",
  ["A caldeira gera muito mais força que rodas d'água.",
   "Como: motores nas laterais de um tanque, queimadores de blaze embaixo e água entrando por bomba.",
   "Dica: o nível da caldeira depende de calor, água e tamanho. Use os óculos para ver o que falta."], "xp:5")
Q("lat_obsidiana", 5, -1, "Chapa Robusta", "create:sturdy_sheet", "create:sturdy_sheet*2", "eng_precisao",
  ["Necessária para as peças de ferrovia.",
   "Como: triture obsidiana. Na montagem em sequência, encha o pó com lava e prense duas vezes."])
Q("lat_trilhos", 6, -1, "Nos Trilhos", "create:track", "create:track*32 create:railway_casing", "lat_obsidiana",
  ["Trens carregam você e a carga por grandes distâncias.",
   "Como: trilhos usam dormentes e pepitas numa montagem em sequência. Aplique a chapa robusta numa carcaça de latão."])
Q("lat_trem", 7, -1, "Todos a Bordo!", "create:track_station", "create:track_station", "lat_trilhos",
  ["A estação monta o trem sobre os trilhos.",
   "Como: coloque a estação ligada ao trilho, entre no modo de montagem, adicione truques, blocos, um assento e os controles. Cole e monte.",
   "Dica: com um condutor e um cronograma, o trem anda sozinho."], "xp:8")
Q("lat_pacotes", 3, -2, "Logística de Pacotes", "create:packager", "create:packager create:stock_link", "lat_carcaca",
  ["O empacotador junta itens de um estoque em pacotes endereçados.",
   "Como: encoste-o num baú ou cofre. O elo de estoque conecta o inventário à rede logística."])
Q("lat_pedidos", 4, -2, "Pedidos Automáticos", "create:stock_ticker", "create:stock_ticker create:package_frogport", "lat_pacotes",
  ["Com o painel de estoque você faz pedidos. Os frogports pegam e soltam pacotes nas correntes transportadoras."], "xp:5")

# ====================================================================== CREATE: ENERGIA E INDUSTRIA
C("Industria", "Tecnologia", "Create: Energia e Indústria", "createaddition:alternator")

Q("ind_fios", 0, 0, "Fios e Bobinas", "createaddition:rolling_mill", "createaddition:rolling_mill createaddition:copper_spool", "",
  ["Este é o ramo elétrico (Create Crafts and Additions).",
   "Como: a laminadora transforma chapas em fio. Junte fios a um carretel para fazer a bobina.",
   "Dica: precisa de prensa para as chapas (aba Fundamentos)."])
Q("eng_energia", 1, 0, "Faísca", "createaddition:alternator", "createaddition:alternator", "ind_fios",
  ["O alternador transforma giro em eletricidade (FE).",
   "Como: é feito nos fabricadores mecânicos, com bobinas, chapas de ferro e liga de andesito.",
   "Dica: o Oritech usa a mesma unidade de energia (FE, que ele chama de RF)."])
Q("ind_conectores", 2, 0, "Rede Elétrica", "createaddition:connector", "createaddition:connector*4", "eng_energia",
  ["Conectores levam energia por fios, sem canos no caminho.",
   "Como: coloque-os nas máquinas e clique em um e depois no outro com a bobina."])
Q("ind_motor", 3, -1, "De Volta ao Giro", "createaddition:electric_motor", "createaddition:electric_motor", "ind_conectores",
  ["O motor elétrico faz o contrário do alternador, com velocidade ajustável.",
   "Dica: ótimo para fábricas longe da sua fonte de força."])
Q("ind_bateria", 3, 1, "Guardar Energia", "createaddition:modular_accumulator", "createaddition:modular_accumulator*2", "ind_conectores",
  ["Acumuladores armazenam FE. Blocos vizinhos formam uma bateria maior."], "xp:4")
Q("ind_veio", 0, 3, "Achar o Veio", "createoreexcavation:vein_finder", "createoreexcavation:vein_finder", "",
  ["O Ore Excavation extrai recursos de veios invisíveis no subsolo.",
   "Como: o detector usa olho do End, ametista e minério de redstone. Use-o no chão para procurar.",
   "Dica: a broca de amostra e o atlas registram os detalhes de cada veio."])
Q("ind_sonda", 1, 3, "Máquina de Perfuração", "createoreexcavation:drilling_machine", "createoreexcavation:drilling_machine createoreexcavation:drill", "ind_veio",
  ["Minera um veio continuamente, sem abrir buracos.",
   "Como: monte-a em chão firme sobre o veio, coloque a broca e dê rotação.",
   "Atenção: alguns veios pedem fluido de perfuração. A receita exige mecanismos de precisão."], "xp:5")
Q("ind_petroleo", 0, 5, "Ouro Negro", "createdieselgenerators:oil_scanner", "createdieselgenerators:oil_scanner", "",
  ["Alguns chunks escondem petróleo cru (Diesel Generators).",
   "Como: clique com o scanner para ver quanto há no chunk. O valor varia conforme o bioma."])
Q("ind_bomba", 1, 5, "Cavalo de Pau", "createdieselgenerators:pumpjack_bearing", "createdieselgenerators:pumpjack_bearing*2 createdieselgenerators:pumpjack_hole", "ind_petroleo",
  ["A bomba de petróleo puxa o óleo do chunk.",
   "Como: use o Ponder para montar o braço, com cabeça, manivela e cola. Leve um cano vertical até a bedrock."])
Q("ind_destilar", 2, 5, "Torre de Destilação", "createdieselgenerators:distillation_controller", "createdieselgenerators:distillation_controller", "ind_bomba",
  ["A destilação transforma petróleo em combustíveis.",
   "Como: aplique o controlador num tanque com pelo menos 3 de altura, aqueça e bombeie o óleo por baixo."])
Q("ind_diesel", 3, 5, "Motor a Diesel", "createdieselgenerators:diesel_engine", "createdieselgenerators:diesel_engine", "ind_destilar",
  ["Uma fonte de rotação compacta e forte.",
   "Como: forneça combustível por cano. Um sinal de redstone desliga o motor.",
   "Dica: há versões modulares e gigantes para fábricas e aeronaves grandes."], "xp:6")
Q("ind_xp", 0, 7, "Experiência Líquida", "create_enchantment_industry:mechanical_grindstone", "create_enchantment_industry:mechanical_grindstone", "",
  ["O Enchantment Industry transforma encantamentos numa linha de produção.",
   "Como: o rebolo mecânico remove encantamentos e rende experiência líquida, que você guarda em tanques."])
Q("arc_tecnomagia", 1, 7, "Tecnomagia", "create_enchantment_industry:blaze_enchanter", "create_enchantment_industry:blaze_enchanter", "",
  ["O Blaze Enchanter encanta itens usando experiência líquida.",
   "Como: na mesa de ferraria, una queimador de blaze, mesa de encantamento e molde de aprimoramento."])
Q("ind_impressora", 2, 7, "Impressora", "create_enchantment_industry:printer", "create_enchantment_industry:printer", "arc_tecnomagia",
  ["Copia livros, inclusive encantados, e renomeia itens.",
   "Como: chapa de latão, bica e bloco de ferro."])
Q("ind_forja", 3, 7, "Forja de Blaze", "create_enchantment_industry:blaze_forger", "create_enchantment_industry:blaze_forger", "arc_tecnomagia",
  ["Funde dois itens iguais, aplica moldes de encantamento e os remove.",
   "Como: na mesa de ferraria, com queimador de blaze, bigorna e o mesmo molde."], "xp:6")

# ====================================================================== AERONAUTICA
C("Aeronautica", "Tecnologia", "Aeronáutica e Veículos", "aeronautics:propeller_bearing")

Q("eng_voo", 0, 0, "Decolagem", "simulated:physics_assembler", "simulated:physics_assembler", "",
  ["O montador físico transforma blocos num veículo com peso e física.",
   "Como: cole a estrutura, segure o botão direito no montador e puxe a alavanca. Qualquer montador desmonta depois.",
   "Atenção: teste primeiro algo pequeno, num mundo de teste ou com cópia do mundo."])
Q("aer_cola", 1, -1, "Cola de Mel", "simulated:honey_glue", "simulated:honey_glue", "eng_voo",
  ["Cola exclusiva para veículos simulados. Evita ligações indesejadas da supercola.",
   "Como: encha uma chapa de ferro com mel na bica. Clique em dois cantos para marcar a área; Ctrl + rolagem ajusta."])
Q("aer_diagrama", 1, 1, "Peso e Equilíbrio", "simulated:contraption_diagram", "simulated:contraption_diagram", "eng_voo",
  ["O diagrama mostra as forças que agem no veículo.",
   "Como: clique com ele no veículo montado.",
   "Dica: blocos têm pesos diferentes. Se o veículo tombar, redistribua a carga."])
Q("aer_balao", 2, -2, "Ar Quente", "aeronautics:white_envelope", "aeronautics:white_envelope*32 aeronautics:adjustable_burner", "eng_voo",
  ["O balão é a forma mais simples de voar.",
   "Como: feche um volume com blocos de envelope, sem frestas, com o queimador embaixo. Ligue o queimador com redstone.",
   "Dica: o empuxo depende do volume. Mais sinal, mais ar quente."], "xp:4")
Q("aer_vapor", 3, -2, "Balão a Vapor", "aeronautics:steam_vent", "aeronautics:steam_vent", "aer_balao",
  ["A saída de vapor sustenta balões usando uma caldeira.",
   "Como: precisa de calor, água e espaço de caldeira, como o motor a vapor."])
Q("aer_altitude", 4, -2, "Altitude", "simulated:altitude_sensor", "simulated:altitude_sensor", "aer_balao",
  ["Quanto mais alto, mais fraco o empuxo. O veículo estabiliza onde empuxo e peso se igualam.",
   "Como: o sensor emite redstone conforme a altura. Com os óculos, mostra a pressão do ar."])
Q("eng_helice", 2, 0, "Asas", "aeronautics:propeller_bearing", "aeronautics:propeller_bearing", "eng_voo",
  ["O mancal de hélice transforma rotação em empuxo.",
   "Como: monte na frente dele uma hélice com pelo menos 2 velas. Mais velas rendem melhor.",
   "Dica: inverter a rotação inverte o empuxo."])
Q("aer_motor", 3, 0, "Força a Bordo", "create:blaze_burner", "check", "eng_helice",
  ["O veículo precisa da própria fonte de rotação.",
   "Como: o motor portátil queima combustível e pode ser abastecido por automação. Um bolo de blaze o superaquece.",
   "Dica: procure por Portable Engine no EMI. Confirme quando seu veículo girar sozinho."], "xp:3")
Q("aer_velas", 4, 0, "Sustentação", "simulated:white_symmetric_sail", "simulated:white_symmetric_sail*8", "eng_helice",
  ["Velas comuns geram sustentação quando o veículo se move: é assim que se faz um avião.",
   "Como: velas simétricas se prendem sozinhas e servem bem para hélices e moinhos."])
Q("aer_leme", 4, 1, "No Comando", "simulated:steering_wheel", "simulated:steering_wheel simulated:throttle_lever", "eng_helice",
  ["Volante e acelerador dão controle preciso.",
   "Como: o volante gera rotação limitada para lemes. A alavanca de aceleração envia redstone gradual: arraste com o botão direito."])
Q("aer_articulacao", 5, 1, "Peças Móveis", "simulated:swivel_bearing", "simulated:swivel_bearing", "aer_leme",
  ["O mancal articulado cria lemes, flapes e torres que se movem mesmo no veículo montado.",
   "Como: a rotação pelo eixo atravessa o mancal; pela engrenagem, ele gira a peça."])
Q("aer_giro", 3, 2, "Giroscópio", "simulated:gyroscopic_mechanism", "simulated:gyroscopic_mechanism", "eng_helice",
  ["Peça central das aeronaves estáveis.",
   "Como: montagem em sequência sobre chapa de ferro: engrenagem, eixo e pepita de latão, repetindo 5 vezes."])
Q("aer_helicoptero", 4, 2, "Helicóptero", "aeronautics:gyroscopic_propeller_bearing", "aeronautics:gyroscopic_propeller_bearing", "aer_giro",
  ["Mantém a hélice em pé, o que o mancal comum não faz.",
   "Dica: virado para baixo, também estabiliza estruturas pesadas no topo. Redstone zera a inclinação."], "xp:6")
Q("aer_navegacao", 5, 2, "Piloto por Instrumentos", "simulated:navigation_table", "simulated:navigation_table simulated:gimbal_sensor", "aer_giro",
  ["A mesa de navegação emite redstone na direção do destino. O sensor de inclinação mede como o veículo está virado."])
Q("aer_porto", 5, -1, "Porto Aéreo", "simulated:docking_connector", "simulated:docking_connector*2", "eng_helice",
  ["Conectores em par prendem dois veículos e deixam passar itens e líquidos.",
   "Como: estenda os dois. Quando alinharem, travam. Recolha um para soltar."])
Q("aer_levitita", 6, -2, "Levitita", "aeronautics:end_stone_powder", "aeronautics:end_stone_powder*16", "aer_balao",
  ["A levitita mantém veículos suspensos. É um objetivo de fim de jogo.",
   "Como: triture pedra do End, prepare a mistura no misturador aquecido (veja no EMI) e cristalize o líquido com calor.",
   "Atenção: ela segura a altura, mas não faz subir. A cristalização não pode ser desfeita."], "xp:10")
Q("eng_rodas", 1, 3, "Pé na Estrada", "offroad:wheel_mount", "offroad:wheel_mount", "eng_voo",
  ["Prefere o chão? Faça um carro ou um caminhão.",
   "Como: coloque os suportes e clique neles com os pneus. Redstone por cima freia; pelos lados, vira."])
Q("aer_tunel", 2, 3, "Tuneladora", "offroad:borehead_bearing", "offroad:borehead_bearing offroad:rockcutting_wheel*2", "eng_rodas",
  ["Uma broca gigante que abre túneis e guarda o que minera.",
   "Como: ponha as rodas de corte na frente do mancal e um baú na estrutura.",
   "Dica: quanto mais blocos ao mesmo tempo, mais lenta. Esvazie quando encher."], "xp:5")

# ====================================================================== ORITECH: FABRICA
C("Oritech", "Tecnologia", "Oritech: A Fábrica", "oritech:assembler_block")

Q("ori_niquel", 0, 0, "Níquel", "oritech:nickel_ingot", "oritech:nickel_ingot*16", "",
  ["O Oritech é um mod de máquinas elétricas. O níquel aparece em quase tudo no começo.",
   "Como: minere e funda. Junte também cobre, ferro, carvão e um pouco de ouro, redstone e diamante.",
   "Atenção: minérios novos só surgem em terreno ainda não gerado. Num mundo antigo, explore além da área já visitada."])
Q("ori_aco", 1, 0, "Aço e Bobinas", "oritech:magnetic_coil", "oritech:steel_ingot*8 oritech:magnetic_coil*4", "ori_niquel",
  ["Aço e bobinas magnéticas são a base das máquinas.",
   "Como: no começo, aço sai de ferro + carvão na bancada. A bobina usa níquel e aço.",
   "Dica: com o Create, o misturador aquecido faz aço com ferro + pó de carvão."])
Q("ori_gerador", 2, 0, "Primeira Corrente", "oritech:basic_generator_block", "oritech:basic_generator_block", "ori_aco",
  ["Queima combustível de fornalha e gera 32 RF/t.",
   "Como: níquel, cobre, 2 bobinas e uma fornalha.",
   "Dica: um basta para começar. Faça mais quando as máquinas pararem."])
Q("ori_cabos", 2, 1, "Cabos e Chave", "oritech:energy_pipe", "oritech:energy_pipe*8 oritech:wrench", "ori_gerador",
  ["Cabos levam energia; a chave configura as ligações.",
   "Como: cabos usam electrum. Clique com a chave na ponta de um cabo para ligar ou desligar; agache e clique para recolher."])
Q("ori_motor", 3, 0, "Motores", "oritech:motor", "oritech:motor*4", "ori_gerador",
  ["Quase toda máquina leva motores.", "Como: níquel, aço e bobinas na bancada. Mais tarde o montador sai mais barato."])
Q("ori_triturador", 4, 0, "Dobrar Minérios", "oritech:pulverizer_block", "oritech:pulverizer_block", "ori_motor",
  ["O pulverizador transforma minério em pó e rende mais que a fundição direta.",
   "Dica: é a primeira máquina que vale a pena deixar sempre ligada. Também tritura zinco do Create."])
Q("ori_fornalha", 4, -1, "Fornalha Elétrica", "oritech:powered_furnace_block", "oritech:powered_furnace_block", "ori_motor",
  ["Funde usando energia. Conforto opcional, mas útil ao lado do pulverizador."])
Q("ori_nucleos", 4, 1, "Núcleos de Máquina", "oritech:machine_core_2", "oritech:machine_core_1*4 oritech:machine_core_2*4", "ori_motor",
  ["Algumas máquinas só funcionam com núcleos ao redor.",
   "Como: clique na máquina para ver os lugares marcados, ou clique com o núcleo na mão para colocá-lo.",
   "Dica: núcleos melhores não aceleram nada. Eles liberam mais melhorias."])
Q("ori_fundicao", 5, 0, "Ligas em Escala", "oritech:foundry_block", "oritech:foundry_block oritech:electrum_ingot*8", "ori_triturador",
  ["A fundição do Oritech gasta bem menos material que a bancada.",
   "Como: electrum é ouro + redstone; adamantina é diamante + níquel; aço é ferro + pó de carvão.",
   "Dica: ela faz latão do Create com cobre + zinco sem precisar de blaze."])
Q("ori_adamantina", 6, 0, "Adamantina", "oritech:adamant_ingot", "oritech:adamant_ingot*4", "ori_fundicao",
  ["Liga necessária para o montador.", "Como: diamante + níquel na fundição ou no misturador aquecido do Create."])
Q("ori_montador", 7, 0, "O Montador", "oritech:assembler_block", "oritech:assembler_block", "ori_adamantina",
  ["Monta componentes sozinho numa grade 2x2, gastando menos que a bancada.",
   "Como: usa fabricadores, alto-forno, motores e adamantina.",
   "Dica: a ordem dos ingredientes não importa."], "xp:5")
Q("ori_centrifuga", 8, 0, "Centrífuga", "oritech:centrifuge_block", "oritech:centrifuge_block", "ori_montador",
  ["Separa e converte materiais. É a porta para carbono, plástico e petróleo.",
   "Dica: há uma receita inicial com garrafas, cobre, motores e blocos de ferro. Para líquidos, instale o addon de fluido."])
Q("ori_carbono", 9, 0, "Fibra de Carbono", "oritech:carbon_fibre_strands", "oritech:carbon_fibre_strands*8", "ori_centrifuga",
  ["Usada em componentes avançados.", "Como: centrifugue pó de carvão."])
Q("ori_plastico", 10, 0, "Plástico", "oritech:plastic_sheet", "oritech:plastic_sheet*8", "ori_carbono",
  ["Há dois caminhos; escolha o que combina com sua base.",
   "Como (biológico): centrifugue trigo compactado com água e depois o biopolímero cru com água.",
   "Como (petróleo): refine óleo em nafta, centrifugue com areia e funda a resina."])
Q("ori_processador", 11, 0, "Unidade de Processamento", "oritech:processing_unit", "oritech:processing_unit*4", "ori_plastico",
  ["O cérebro das máquinas melhores.", "Como: plástico, fibra de carbono, electrum e redstone no montador."], "xp:6")
Q("ori_addons", 8, 1, "Melhorias", "oritech:machine_speed_addon", "oritech:machine_speed_addon oritech:machine_efficiency_addon", "ori_nucleos ori_montador",
  ["Addons são blocos que melhoram a máquina: velocidade, eficiência e outras funções.",
   "Como: encaixe-os nos pontos marcados e clique na máquina. Azul está ligado; rosa, desconectado.",
   "Dica: o extensor abre mais encaixes, limitado pela qualidade dos núcleos."])
Q("ori_bateria", 7, 1, "Bateria Básica", "oritech:basic_battery", "oritech:basic_battery*2", "ori_montador",
  ["Componente de armazenamento de energia.", "Como: plástico, electrum e aço."])
Q("ori_logistica", 3, 2, "Transporte de Itens", "oritech:item_pipe", "oritech:item_pipe*16", "ori_cabos",
  ["Canos ligam máquinas e baús.",
   "Atenção: o cano de itens não guarda nada. Configure a ponta para extrair do inventário; funis não conseguem empurrar para dentro dele."])
Q("ori_biocombustivel", 5, 2, "Energia Verde", "oritech:bio_generator_block", "oritech:bio_generator_block", "ori_nucleos",
  ["Queima biomassa a partir de 64 RF/t. Ótimo ao lado de uma fazenda automática.",
   "Como: usa aço biológico e uma comporta de fluxo, então volte depois dos lasers."])

# ====================================================================== ORITECH: FRONTEIRA
C("OritechAvancado", "Tecnologia", "Oritech: A Fronteira", "oritech:laser_arm_block")

Q("ora_lente", 0, 0, "Lente Endérica", "oritech:enderic_lens", "oritech:enderic_lens", "",
  ["Primeiro passo para os lasers. Antes, monte o montador (aba A Fábrica).",
   "Como: adamantina, fibra de carbono e composto endérico no montador."])
Q("ora_laser", 1, 0, "Laser Endérico", "oritech:laser_arm_block", "oritech:laser_arm_block oritech:target_designator", "ora_lente",
  ["Gasta muita energia para minerar à distância ou enviar energia sem cabos.",
   "Como: aponte o laser usando o designador de alvo.",
   "Atenção: em aeronaves, o patch de compatibilidade avisa que lasers ainda podem falhar."], "xp:5")
Q("ora_fluxita", 2, 0, "Fluxita", "oritech:fluxite", "oritech:fluxite*8", "ora_laser",
  ["Material essencial para quase tudo daqui em diante.",
   "Como: mire o laser em ametista crescida. Ele não destrói o bloco gerador e acelera o crescimento."])
Q("ora_fluxgate", 3, 0, "Comporta de Fluxo", "oritech:flux_gate", "oritech:flux_gate*2", "ora_fluxita",
  ["Controla grandes fluxos de energia.", "Como: unidade de processamento, fluxita e platina no montador.",
   "Dica: a platina sai de minérios próprios e de subprodutos do níquel."])
Q("ora_forja_frag", 4, -1, "Forja de Fragmentos", "oritech:fragment_forge_block", "oritech:fragment_forge_block", "ora_fluxgate",
  ["Quebra minérios em aglomerados e aumenta muito o rendimento, com subprodutos.",
   "Como: leve os aglomerados à centrífuga. O addon de rendimento dobra os subprodutos.",
   "Dica: o ventilador do Create também lava aglomerados de níquel, platina e urânio."], "xp:6")
Q("ora_energita", 4, 0, "Energita", "oritech:energite_ingot", "oritech:energite_ingot*4", "ora_fluxita",
  ["Liga para armazenar e distribuir muita energia.", "Como: níquel + fluxita na fundição ou no misturador aquecido."])
Q("ora_bat_avancada", 5, 0, "Bateria Avançada", "oritech:advanced_battery", "oritech:advanced_battery", "ora_energita",
  ["Alimenta equipamentos avançados.", "Como: electrum, aço e energita."])
Q("ora_ferramentas", 6, -1, "Ferramentas Elétricas", "oritech:hand_drill", "oritech:hand_drill", "ora_bat_avancada",
  ["A broca manual não quebra e serve como picareta e pá, usando energia.",
   "Como: recarregue no carregador. Aceita Eficiência, Fortuna e Toque de Seda."])
Q("ora_jetpack", 6, 0, "Mochila a Jato", "oritech:jetpack", "oritech:jetpack", "ora_bat_avancada",
  ["Segure o pulo para voar.", "Dica: combustível turbo deixa o voo bem mais rápido. Não existe modo de pairar."], "xp:8")
Q("ora_exo", 6, 1, "Exotraje", "oritech:exo_chestplate", "oritech:exo_helmet oritech:exo_chestplate oritech:exo_leggings oritech:exo_boots", "ora_bat_avancada",
  ["Armadura tecnológica completa.", "Como: chapas de máquina e bateria avançada no peitoral."], "xp:8")
Q("ora_refinaria", 1, 2, "Refinaria", "oritech:refinery_block", "oritech:refinery_block", "",
  ["Processa itens com líquidos e separa várias saídas. É o caminho do petróleo.",
   "Dica: módulos extras ampliam as saídas. A bomba do Oritech esvazia poços inteiros."])
Q("ora_combustivel", 2, 2, "Gerador a Combustível", "oritech:fuel_generator_block", "oritech:fuel_generator_block", "ora_refinaria",
  ["Gera 256 RF/t. Óleo cru já funciona, mas combustível refinado rende muito mais.",
   "Atenção: a energia sai apenas pelos dois pontos amarelos da frente."], "xp:6")
Q("ora_atomica", 5, -2, "Forja Atômica", "oritech:atomic_forge_block", "oritech:atomic_forge_block", "ora_fluxgate",
  ["Fabrica circuitos de ponta e materiais reforçados. É alimentada por lasers.",
   "Como: pede comportas de fluxo e duratina. A primeira duratina pode sair de platina + netherita na fundição."])
Q("ora_duratina", 4, -2, "Duratina", "oritech:duratium_ingot", "oritech:duratium_ingot*4", "ora_fluxgate",
  ["Liga densa para reatores e aceleradores.",
   "Como: platina + netherita na fundição, ou platina + folhas de carbono reforçado na forja atômica."])
Q("ora_prometeu", 6, -2, "Prometeum", "oritech:prometheum_ingot", "oritech:prometheum_ingot", "ora_atomica",
  ["O material final do Oritech.",
   "Como: compensador de Heisenberg e cristais sobrecarregados na forja atômica."], "xp:30 minecraft:netherite_ingot")
Q("ora_extrator", 7, -2, "Extrator de Bedrock", "oritech:deep_drill_block", "oritech:deep_drill_block", "ora_atomica",
  ["Extrai recursos infinitos de nós presos na bedrock.",
   "Dica: pedregulhos de minério na superfície indicam um nó logo abaixo."], "xp:10")
Q("ora_drones", 7, -1, "Drones de Carga", "oritech:drone_port_block", "oritech:drone_port_block*2", "ora_atomica",
  ["Levam itens e líquidos entre portos distantes.",
   "Como: ligue os portos com o designador. Eles precisam de 50 blocos de distância e chunks carregados."], "xp:8")
Q("ora_ciber", 2, 4, "Corpo Aprimorado", "oritech:augment_application_block", "oritech:augment_application_block oritech:simple_augment_station", "",
  ["O centro de aprimoramento dá melhorias permanentes: vida, armadura, velocidade e mineração.",
   "Como: a estação de pesquisa fica junto ao centro e precisa de 3 núcleos."], "xp:8")
Q("ora_reator", 4, 4, "Reator Nuclear", "oritech:reactor_controller", "oritech:reactor_controller oritech:reactor_rod oritech:uranium_pellet", "ora_duratina",
  ["Muita energia, com risco real de explosão.",
   "Como: paredes de reator em caixa, controlador na parede, varetas por dentro e porta de combustível no teto sobre elas.",
   "Atenção: use ventilações, canos de calor e absorvedores com gelo. Acima de 2000 °C por um tempo, derrete. Teste num mundo separado."], "xp:15")
Q("ora_acelerador", 6, 4, "Acelerador de Partículas", "oritech:accelerator_controller", "oritech:accelerator_controller oritech:accelerator_motor oritech:accelerator_ring*8", "ora_reator",
  ["Colide partículas para criar itens que não existem de outro jeito.",
   "Como: monte um anel de guias e motores. Acelere uma partícula e lance uma segunda, lenta, no mesmo anel.",
   "Atenção: curvas apertadas demais fazem a partícula escapar e causar estragos."], "xp:20")
