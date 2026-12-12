# ====================================================================== THAUMATURGE: PRIMEIROS SEGREDOS
C("Thaum", "Magia", "Thaumaturge: Segredos", "thaumaturge:thaumonomicon")

Q("th_cristais", 0, 0, "Cristais de Vis", "thaumaturge:crystal_aer", "check", "",
  ["Cristais de vis são a primeira pista desse caminho.",
   "Como: explore o subsolo e procure cristais coloridos. Recolha tipos diferentes e guarde.",
   "Dica: o Thaumaturge tem um diário próprio. Ele explica cada passo; estas quests mostram o rumo.",
   "Confirme quando tiver os primeiros."])
Q("th_po", 1, 0, "Salis Mundus", "thaumaturge:salis_mundus", "thaumaturge:salis_mundus*4", "th_cristais",
  ["O pó que desperta objetos comuns.", "Como: tigela, sílex, redstone e cristais de vis. Veja a receita no EMI."])
Q("th_livro", 2, 0, "Thaumonomicon", "thaumaturge:thaumonomicon", "thaumaturge:thaumonomicon", "th_po",
  ["Seu diário de pesquisas.",
   "Como: depois de achar os cristais, durma até ter um sonho estranho. Então use o pó numa estante.",
   "Dica: se o pó disser que falta conhecimento, ainda há um passo anterior."], "xp:8")
Q("th_bancada", 3, -1, "Bancada Arcana", "thaumaturge:arcane_workbench", "thaumaturge:arcane_workbench", "th_livro",
  ["Fabrica itens que pedem vis.", "Como: use o salis mundus numa bancada comum.", "Dica: muitas receitas pedem cristais além dos ingredientes."])
Q("th_lupa", 4, -1, "Thaumômetro", "thaumaturge:thaumometer", "thaumaturge:thaumometer", "th_bancada",
  ["Examina blocos, itens e criaturas e revela os aspectos de cada um.",
   "Como: ouro, vidro e os seis cristais primordiais na bancada arcana.",
   "Dica: neste modpack, materiais brutos de vários outros mods também têm aspectos para examinar."], "xp:8")
Q("th_pesquisa", 5, -1, "Mesa de Pesquisa", "thaumaturge:research_table", "thaumaturge:scribing_tools thaumaturge:table_wood", "th_lupa",
  ["Pesquisar libera receitas. Examinar o mundo rende pontos para estudar.",
   "Como: ferramentas de escrita usam frasco, pena e tinta preta. Siga o diário para montar a mesa de pesquisa."])
Q("th_cadinho", 3, 1, "Cadinho", "thaumaturge:crucible", "thaumaturge:crucible", "th_livro",
  ["A alquimia transforma a matéria pelos aspectos.",
   "Como: com a pesquisa de alquimia, use o pó num caldeirão.",
   "Dica: ponha fogo embaixo, encha de água, espere ferver, jogue itens com os aspectos pedidos e por último o catalisador."], "xp:8")
Q("th_nitor", 4, 1, "Nitor", "thaumaturge:nitor_yellow", "thaumaturge:nitor_yellow*2", "th_cadinho",
  ["Uma chama fria que ilumina e aquece o cadinho.", "Como: Potentia, Ignis e Lux, com pó de pedra luminosa como catalisador."])
Q("th_taumio", 5, 1, "Táumio", "thaumaturge:ingot_thaumium", "thaumaturge:ingot_thaumium*4", "th_cadinho",
  ["O primeiro metal mágico.", "Como: no cadinho, junte Praecantatio e Terra e use ferro como catalisador."], "xp:8")
Q("th_oculos", 4, 2.5, "Óculos de Revelação", "thaumaturge:goggles_revealing", "thaumaturge:goggles_revealing", "",
  ["Revelam coisas ocultas e reduzem o custo de vis.", "Como: latão (o do Create serve), couro e dois thaumômetros."], "xp:8")
Q("th_varinha", 2, -2.5, "A Primeira Varinha", "thaumaturge:wand", "check", "th_livro",
  ["Varinhas guardam vis e canalizam focos.",
   "Como: antes, conheça as profundezas e os picos mais altos do mundo, como o diário pede. A varinha inicial leva duas ponteiras de ferro e um graveto.",
   "Confirme quando fizer a sua."], "xp:10")
Q("th_aura", 1, 2.5, "Aura e Fluxo", "thaumaturge:flux_goo_bucket", "check", "",
  ["O mundo tem uma aura, concentrada em nodos. Magia descuidada vira fluxo, a vis suja.",
   "Atenção: essência derramada e acidentes geram fluxo. Em excesso, ele abre fendas e espalha a corrupção.",
   "Dica: o thaumômetro mostra o fluxo como uma barra escura."])
Q("th_distorcao", 2, 2.5, "Distorção", "thaumaturge:sanity_soap", "check", "",
  ["Estudar o proibido deixa marcas: a distorção afeta a mente e o corpo.",
   "Atenção: parte passa com o tempo, parte pode ficar. Leia o diário antes de pesquisar o que parece perigoso."])

# ====================================================================== THAUMATURGE: ARTES
C("ThaumArtes", "Magia", "Thaumaturge: Artes", "thaumaturge:infusion_matrix")

# alquimia
Q("th_fundidor", 0, 0, "Fundidor de Essência", "thaumaturge:smelter_basic", "thaumaturge:smelter_basic thaumaturge:alembic", "",
  ["Derrete itens e separa a essência deles.", "Como: pede chapas de latão, o cadinho e uma fornalha. O alambique recolhe a essência.",
   "Dica: precisa das pesquisas do Thaumonomicon (capítulo Segredos)."])
Q("th_jarras", 1, 0, "Jarras Protegidas", "thaumaturge:jar_normal", "thaumaturge:jar_normal*4", "",
  ["Guardam essência com segurança.", "Como: vidraças e lajes de madeira na bancada arcana.", "Atenção: essência exposta vira fluxo."])
Q("th_tubos", 2, 0, "Tubos de Essência", "thaumaturge:tube", "thaumaturge:tube*8", "th_jarras",
  ["Transportam essência entre máquinas e jarras."])
Q("th_catalise", 3, 0, "Thaumatorium", "thaumaturge:thaumatorium", "check", "th_fundidor",
  ["Alquimia automatizada a partir de um multibloco.", "Como: o diário mostra a montagem; o salis mundus a ativa.", "Confirme quando funcionar."], "xp:10")
# artificio
Q("th_bau", 0, 2, "Baú Faminto", "thaumaturge:hungry_chest", "thaumaturge:hungry_chest", "",
  ["Engole os itens que caem sobre ele."])
Q("th_broca", 1, 2, "Perfuratriz Arcana", "thaumaturge:arcane_bore", "thaumaturge:arcane_bore", "",
  ["Minera sozinha com energia mágica."], "xp:8")
Q("th_espelho", 2, 2, "Espelho Mágico", "thaumaturge:mirror", "thaumaturge:mirror*2", "",
  ["Espelhos ligados transportam itens à distância."], "xp:8")
Q("th_ferramenta", 3, 2, "Equipamento de Táumio", "thaumaturge:thaumium_pickaxe", "thaumaturge:thaumium_pickaxe thaumaturge:thaumium_sword", "",
  ["Ferramentas resistentes e fáceis de encantar."])
# infusao
Q("th_matriz", 0, 4, "Matriz Rúnica", "thaumaturge:infusion_matrix", "thaumaturge:infusion_matrix thaumaturge:pedestal_arcane*4", "",
  ["O coração do altar de infusão.", "Como: monte o altar conforme o diário e ative com salis mundus.",
   "Atenção: infusões instáveis causam acidentes. Estabilizadores e simetria ajudam."], "xp:15")
Q("th_botas", 1, 4, "Botas do Viajante", "thaumaturge:traveller_boots", "thaumaturge:traveller_boots", "th_matriz",
  ["Deixam a caminhada rápida e leve."], "xp:8", opcional=True)
Q("th_elemental", 2, 4, "Ferramenta Elemental", "thaumaturge:elemental_pickaxe", "thaumaturge:elemental_pickaxe", "th_matriz",
  ["Ferramentas com o poder de um elemento."], "xp:10", opcional=True)
Q("th_arreio", 3, 4, "Arreio Taumostático", "thaumaturge:thaumostatic_harness", "thaumaturge:thaumostatic_harness", "th_matriz",
  ["Voo movido a essência."], "xp:15", opcional=True)
# auromancia
Q("th_focos", 0, 6, "Manipulador Focal", "thaumaturge:focal_manipulator", "thaumaturge:focal_manipulator thaumaturge:focus_1", "",
  ["Grava magias em focos para a varinha.", "Dica: comece pela varinha (capítulo Segredos)."], "xp:10")
Q("th_recarga", 1, 6, "Pedestal de Recarga", "thaumaturge:recharge_pedestal", "thaumaturge:recharge_pedestal", "",
  ["Recarrega itens que guardam vis."])
Q("th_bateria", 2, 6, "Bateria de Vis", "thaumaturge:vis_battery", "thaumaturge:vis_battery", "",
  ["Armazena vis para usar depois."])
# golens
Q("th_golem", 0, 8, "Sino do Golemante", "thaumaturge:golem_bell", "thaumaturge:golem_bell", "",
  ["Golens trabalham para você.", "Como: pesquise golemancia; a prensa de golens é um multibloco ativado com salis mundus."])
Q("th_selos", 1, 8, "Selos de Trabalho", "thaumaturge:seal_blank", "thaumaturge:seal_blank*4", "",
  ["Selos dizem ao golem o que fazer: colher, guardar, proteger e mais."])
# perigos e alem
Q("th_limpeza", 0, 10, "Limpeza de Fluxo", "thaumaturge:flux_scrubber", "thaumaturge:flux_scrubber", "",
  ["Remove a sujeira mágica antes que ela vire problema."], "xp:10")
Q("th_vazio", 1, 10, "Metal do Vazio", "thaumaturge:ingot_void", "thaumaturge:ingot_void*4", "",
  ["Um metal de natureza sombria.", "Atenção: o caminho até ele costuma trazer distorção."], "xp:15", opcional=True)
Q("th_alem", 2, 10, "As Terras Exteriores", "thaumaturge:eldritch_eye", "dim:thaumaturge:outer_lands", "",
  ["Uma dimensão antiga, com salas labirínticas e guardiões.", "Dica: o diário guia até o portal. Vá bem preparado."], "xp:30", opcional=True, forma="gear")
maestria("mestre_thaum", "ThaumArtes", 5, 5, "Taumaturgo", "thaumaturge:thaumonomicon",
  "th_catalise th_broca th_espelho th_elemental th_arreio th_focos th_bateria th_golem th_limpeza th_alem", 4,
  ["Alquimia, artifício, infusão, auromancia ou golens: escolha suas artes."], "xp:30")

# ====================================================================== LANTERNAS: MUNDOS DAS TROPAS
C("MundosLuz", "Lanternas", "Lanternas: Mundos das Tropas", "createlanterns:oa_flower")

MUNDOS = [
 ("oa", "Oa", "Verde", "O mundo dos Guardiões. A Bateria Central repõe a própria carga 10 vezes mais rápido aqui."),
 ("korugar", "Korugar", "Amarela", "Um mundo ligado à luz do medo."),
 ("ysmault", "Ysmault", "Vermelha", "Um mundo ligado à luz da raiva."),
 ("odym", "Odym", "Azul", "Um mundo ligado à luz da esperança."),
 ("zamaron", "Zamaron", "Violeta", "Um mundo ligado à luz do amor."),
 ("okaara", "Okaara", "Laranja", "Um mundo ligado à luz da ganância."),
 ("ryut", "Ryut", "Negra", "Um mundo ligado à luz da morte."),
]
for n, (mundo, nome, cor, texto) in enumerate(MUNDOS):
    Q(f"ml_{mundo}", (n % 4) + 1.5, -1 + 2 * (n // 4), nome, "createlanterns:oa_flower", f"dim:createlanterns:{mundo}", "",
      [f"{texto} É o planeta natal da luz {cor.lower()}.",
       "Dica: procure lagos e nascentes de luz líquida e leve baldes. É outra forma de obtê-la, além das receitas."], "xp:25", opcional=True)
maestria("mestre_mundos", "MundosLuz", 6.5, 0, "Viajante do Espectro", "createlanterns:power_core",
  "ml_oa ml_korugar ml_ysmault ml_odym ml_zamaron ml_okaara ml_ryut", 3, ["Visite os mundos que combinam com a sua luz."], "xp:40")
