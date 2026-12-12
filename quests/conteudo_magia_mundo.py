# ====================================================================== INICIO
C("Inicio", "Comeco", "Início", "minecraft:compass")

Q("inicio_boas_vindas", 0, 0, "Quatro Caminhos", "minecraft:compass", "check", "",
  ["Bem-vindo! Escolha entre tecnologia, magia, exploração e construção. Nenhum caminho trava o outro.",
   "Como: cada capítulo tem trilhas independentes. Siga as setas para saber o que vem antes.",
   "Confirme a tarefa e escolha um kit inicial."])
Q("inicio_jei", 1, -1, "Consultar Receitas", "minecraft:knowledge_book", "check", "inicio_boas_vindas",
  ["O EMI é seu manual de instruções. Ele mostra as receitas de todos os mods, inclusive as que vêm do JEI.",
   "Como: com o mouse sobre um item, R mostra como fazer e U mostra para que serve. Na busca, @create filtra por mod.",
   "Dica: no EMI dá para favoritar itens (tecla A) e abrir a árvore de uma receita para ver tudo o que ela pede.",
   "Atenção: mantenha o JEI instalado. Ele fica escondido, mas o EMI usa as receitas dele."])
Q("inicio_ultimine", 1, 0, "Mineração em Área", "minecraft:iron_pickaxe", "check", "inicio_boas_vindas",
  ["O FTB Ultimine quebra blocos ligados de uma vez.",
   "Como: segure a tecla da crase (acima do Tab) enquanto quebra um bloco.",
   "Atenção: gasta mais fome."])
Q("inicio_mapa", 1, 1, "Mapa e Equipe", "minecraft:filled_map", "check", "inicio_boas_vindas",
  ["O mapa principal é o da Xaero: M abre o mapa do mundo, = e - dão zoom no minimapa e Insert cria um marcador. Marque a base e os lugares interessantes.",
   "Como: para proteger a base, aperte End ou use o botão de reivindicar do FTB Chunks no inventário. O FTB Chunks serve só para isso, e as áreas reivindicadas aparecem na tela dele. No FTB Teams, a equipe compartilha o progresso."])
Q("inicio_morte", 2, 1, "Se Você Cair", "minecraft:bone", "check", "inicio_mapa",
  ["Ao morrer, seus itens ficam num corpo no local, em vez de se espalharem.",
   "Dica: anote o lugar no mapa e vá buscá-los."])
Q("inicio_conforto", 2, -1, "Dormir na Estrada", "comforts:sleeping_bag_red", "comforts:sleeping_bag_red", "inicio_jei",
  ["O saco de dormir pula a noite sem mudar seu ponto de renascimento. Ótimo para expedições."])
Q("trofeu_engenheiro", 4, -2, "Troféu: Engenheiro", "create:precision_mechanism", "check", "eng_precisao fer_manyullyn",
  ["Conclua Mestre Engenheiro (Create: Latão) OU Mestre Ferreiro (Ferreiro). Depois confirme aqui."], dep_um=True)
Q("trofeu_arcanista", 4, -1, "Troféu: Arcanista", "ars_nouveau:archmage_spell_book", "check", "arc_arquimago arc_grimorio",
  ["Conclua Arquimago (Ars Nouveau) OU Grande Grimório (Iron's). Depois confirme aqui."], dep_um=True)
Q("trofeu_explorador", 4, 0, "Troféu: Explorador", "minecraft:end_stone", "check", "exp_end",
  ["Conclua Além do Fim (Explorador). Depois confirme aqui."])
Q("trofeu_arquiteto", 4, 1, "Troféu: Arquiteto", "create:schematicannon", "check", "arq_canhao",
  ["Conclua Mestre de Obras (Arquiteto). Depois confirme aqui."])
Q("inicio_lenda", 6, -0.5, "Lenda dos Céus", "aeronautics:propeller_bearing", "check",
  "trofeu_engenheiro trofeu_arcanista trofeu_explorador trofeu_arquiteto",
  ["Obtenha 2 troféus quaisquer, na ordem que quiser.",
   "Agora construa sua maior aeronave!"], dep_min=2, tamanho=2.0, forma="hexagon")

# ====================================================================== ARMAZENAMENTO
C("Armazenamento", "Comeco", "Armazenamento", "functionalstorage:oak_1")

Q("arm_mochila", 0, 0, "Mochila", "sophisticatedbackpacks:backpack", "sophisticatedbackpacks:backpack", "",
  ["Seu inventário extra, que se coloca no chão como baú.", "Como: linha, couro e um baú."])
Q("arm_mochila_up", 1, 0, "Mochila Inteligente", "sophisticatedbackpacks:pickup_upgrade", "sophisticatedbackpacks:upgrade_base sophisticatedbackpacks:pickup_upgrade", "arm_mochila",
  ["Melhorias fazem a mochila trabalhar sozinha: coletar, atrair itens, alimentar você ou fabricar.",
   "Como: faça a base de melhoria e transforme-a na que quiser. Coloque dentro da mochila."])
Q("inicio_inventario", 0, 2, "Casa Arrumada", "toms_storage:storage_terminal", "toms_storage:storage_terminal", "",
  ["O terminal do Tom's Storage mostra vários baús numa tela só, com busca.",
   "Como: precisa de um conector ligado aos baús; veja a próxima quest."])
Q("arm_conector", 1, 2, "Rede de Baús", "toms_storage:inventory_connector", "toms_storage:inventory_connector toms_storage:inventory_cable*8", "inicio_inventario",
  ["O conector reúne os inventários encostados nele ou ligados por cabos.",
   "Como: encoste o terminal no conector."])
Q("arm_fabricar", 2, 2, "Terminal de Fabricação", "toms_storage:crafting_terminal", "toms_storage:crafting_terminal", "arm_conector",
  ["Fabrique usando direto o estoque da rede.", "Dica: o EMI preenche a grade com o botão +."], "xp:3")
Q("inicio_gavetas", 0, 4, "Gavetas", "functionalstorage:oak_1", "functionalstorage:oak_1 functionalstorage:storage_controller", "",
  ["Cada gaveta guarda uma quantidade enorme de um único item.",
   "Como: faça gavetas e um controlador para tratar várias como um só inventário."])
Q("arm_ligar", 1, 4, "Ligar Gavetas", "functionalstorage:linking_tool", "functionalstorage:linking_tool", "inicio_gavetas",
  ["A ferramenta de ligação diz ao controlador quais gavetas fazem parte da rede.",
   "Como: clique no controlador e depois nas gavetas."])
Q("arm_melhorias", 2, 4, "Mais Capacidade", "functionalstorage:copper_upgrade", "functionalstorage:copper_upgrade*2", "inicio_gavetas",
  ["Melhorias multiplicam o espaço. A de vazio destrói o excesso, útil em fazendas.",
   "Atenção: com a de vazio, o que sobrar é perdido."])
Q("arm_compactar", 2, 5, "Gaveta Compactadora", "functionalstorage:compacting_drawer", "functionalstorage:compacting_drawer", "inicio_gavetas",
  ["Converte sozinha entre pepitas, lingotes e blocos."])
Q("arm_organizar", 0, -2, "Inventário sem Bagunça", "minecraft:chest", "check", "",
  ["Atalhos que poupam tempo: arraste segurando o botão para espalhar itens e use a rolagem para movê-los um a um (Mouse Tweaks).",
   "Dica: o espaço de lixeira apaga itens indesejados, e o Polymorph deixa escolher entre receitas iguais."])

# ====================================================================== FERREIRO
C("Ferreiro", "Tecnologia", "Ferreiro (Modern Foundry)", "modernfoundry:pickaxe")

Q("fer_livro", 0, 0, "Leia o Manual", "modernfoundry:materials_and_you", "modernfoundry:materials_and_you", "",
  ["O Modern Foundry é um port não oficial do Tinkers: ferramentas feitas de peças que você troca e melhora.",
   "Como: livro + modelo em branco (tábuas e gravetos). O guia explica cada material.",
   "Atenção: o autor avisa que as armaduras ainda estão em desenvolvimento."])
Q("fer_bancadas", 1, -1, "Oficina", "modernfoundry:part_builder", "modernfoundry:part_builder modernfoundry:tinker_station", "fer_livro",
  ["O construtor de peças esculpe peças; a estação as une numa ferramenta.",
   "Como: modelos em branco com tábuas."])
Q("fer_picareta", 2, -1, "Sua Ferramenta", "modernfoundry:pickaxe", "modernfoundry:pickaxe", "fer_bancadas",
  ["Cada material dá durabilidade, velocidade e uma característica própria.",
   "Dica: a ferramenta se conserta na estação. Quando danificada, não precisa fazer outra."])
Q("fer_modificar", 3, -1, "Modificadores", "minecraft:redstone", "check", "fer_picareta",
  ["Modificadores melhoram a ferramenta, usando espaços limitados.",
   "Como: na estação, junte a ferramenta ao material (redstone, por exemplo). O guia lista as opções.",
   "Confirme depois de aplicar o primeiro."], "xp:4")
Q("fer_grout", 1, 1, "Massa Refratária", "modernfoundry:grout", "modernfoundry:grout*8", "fer_livro",
  ["O começo da metalurgia.", "Como: bola de argila + areia + cascalho. Funda para obter tijolos ígneos."])
Q("fer_fundidor", 2, 1, "Metal Líquido", "modernfoundry:seared_melter", "modernfoundry:seared_melter", "fer_grout",
  ["O fundidor derrete metais em pequena escala.",
   "Como: coloque um aquecedor com combustível ou um tanque com lava embaixo dele."])
Q("fer_moldagem", 3, 1, "Moldagem", "modernfoundry:seared_table", "modernfoundry:seared_table modernfoundry:seared_basin modernfoundry:seared_faucet", "fer_fundidor",
  ["A torneira leva o metal à mesa (peças e lingotes) ou à bacia (blocos).",
   "Dica: moldes de areia se gastam; moldes de ouro são permanentes."])
Q("fer_molde_ouro", 4, 1, "Molde de Ouro", "modernfoundry:pick_head_cast", "modernfoundry:pick_head_cast", "fer_moldagem",
  ["Um molde reutilizável para cabeças de picareta.",
   "Como: coloque uma cabeça de picareta na mesa e despeje ouro derretido."])
Q("fer_fundicao_grande", 4, 2, "A Grande Fornalha", "modernfoundry:smeltery_controller", "modernfoundry:smeltery_controller", "fer_moldagem",
  ["A fundição grande derrete muito e mistura ligas sozinha.",
   "Como: na bacia, despeje cobre derretido sobre um bloco de tijolos ígneos para criar o controlador.",
   "Dica: monte piso e paredes ígneas, com tanque de combustível e dreno. O guia mostra o formato."], "xp:6")
Q("fer_ligas", 5, 2, "Primeiras Ligas", "modernfoundry:rose_gold_ingot", "modernfoundry:rose_gold_ingot*4", "fer_fundicao_grande",
  ["Metais certos, juntos na fundição, formam ligas.",
   "Como: ouro rosa é cobre + ouro. Outras: slimesteel (ferro, slime celeste e pedra ígnea) e bronze de ametista (cobre e ametista)."])
Q("fer_cobalto", 6, 2, "Cobalto do Nether", "modernfoundry:cobalt_ingot", "modernfoundry:cobalt_ingot*4", "fer_ligas",
  ["Minério do Nether, base dos melhores materiais."])
Q("fer_manyullyn", 7, 2, "Mestre Ferreiro", "modernfoundry:manyullyn_ingot", "modernfoundry:manyullyn_ingot", "fer_cobalto",
  ["Uma das ligas mais fortes. Vale para o troféu de Engenheiro.",
   "Como: 3 partes de cobalto para 1 de detritos antigos, derretidos na fundição grande.",
   "Atenção: pede combustível quente o bastante (veja a temperatura no EMI)."])
Q("fer_bigorna", 5, 3, "Ferramentas Grandes", "modernfoundry:tinkers_anvil", "modernfoundry:tinkers_anvil", "fer_fundicao_grande",
  ["A bigorna monta martelos, escavadeiras e outras ferramentas de área."], "xp:5")
Q("fer_fundicao", 8, 2, "Fundição do Nether", "modernfoundry:foundry_controller", "modernfoundry:foundry_controller", "fer_manyullyn",
  ["Uma segunda estrutura, feita de materiais do Nether, voltada a extrair subprodutos.",
   "Como: faça tijolos escaldados e despeje obsidiana derretida sobre eles na bacia.",
   "Dica: leia o guia Fantastic Foundry."], "xp:8")
Q("fer_ilhas", 2, 3, "Ilhas de Slime", "minecraft:slime_block", "struct:modernfoundry:sky_slime_island", "fer_livro",
  ["Há ilhas de slime no céu, no oceano, no Nether e no End, com árvores e materiais próprios."], "xp:5")
Q("fer_nivel", 6, 3, "Ferramentas que Aprendem", "minecraft:experience_bottle", "check", "fer_picareta", [], "xp:5")

# ====================================================================== ARS NOUVEAU
C("Arcanista", "Magia", "Ars Nouveau", "ars_nouveau:novice_spell_book")

Q("arc_inicio", 0, 0, "O Chamado da Magia", "ars_nouveau:worn_notebook", "check", "",
  ["Há duas escolas. No Ars você monta os próprios feitiços; no Iron's (outro capítulo) você coleciona feitiços prontos. Faça uma ou as duas.",
   "Confirme para começar."])
Q("ars_caderno", 1, 0, "Caderno Gasto", "ars_nouveau:worn_notebook", "ars_nouveau:worn_notebook", "arc_inicio",
  ["É o guia do Ars dentro do jogo. Consulte-o sempre.", "Como: livro + lápis-lazúli."])
Q("arc_ars", 2, 0, "Primeiro Grimório", "ars_nouveau:novice_spell_book", "ars_nouveau:novice_spell_book", "ars_caderno",
  ["Um feitiço une uma Forma (como atirar), um Efeito (o que acontece) e Aprimoramentos opcionais.",
   "Como: caderno ou livro + pá, picareta, machado e espada de ferro.",
   "Dica: cada glifo aumenta o custo de mana."])
Q("ars_mesa", 3, -1, "Aprender Glifos", "ars_nouveau:scribes_table", "ars_nouveau:scribes_table", "arc_ars",
  ["Novos glifos ampliam o que sua magia faz.",
   "Como: use o grimório na mesa do escriba, escolha o glifo, jogue os itens pedidos e pague com experiência. Use o glifo criado para aprendê-lo."])
Q("ars_imbuir", 3, 0, "Gemas de Fonte", "ars_nouveau:imbuement_chamber", "ars_nouveau:imbuement_chamber ars_nouveau:source_gem*8", "arc_ars",
  ["Fonte é a energia mágica das máquinas do Ars.",
   "Como: faça a câmara com tábuas de archwood e ouro. Coloque ametista ou lápis-lazúli para virar gema de fonte.",
   "Dica: as árvores archwood são coloridas e crescem em florestas próprias."])
Q("ars_jarra", 4, 0, "Guardar Fonte", "ars_nouveau:source_jar", "ars_nouveau:source_jar*2", "ars_imbuir",
  ["Jarras acumulam fonte. A câmara de imbuição usa jarras próximas e fica mais rápida."])
Q("ars_gerar", 5, 0, "Gerar Fonte", "ars_nouveau:agronomic_sourcelink", "ars_nouveau:agronomic_sourcelink", "ars_jarra",
  ["Sourcelinks produzem fonte e a mandam para jarras próximas.",
   "Como: o agronômico aproveita o crescimento de plantas e árvores até 15 blocos. Há também o vulcânico, que queima combustível.",
   "Dica: plantas mágicas rendem bônus."])
Q("ars_pedestais", 5, 1, "Essências", "ars_nouveau:arcane_pedestal", "ars_nouveau:arcane_pedestal*3", "ars_imbuir",
  ["Com itens em pedestais ao lado, a câmara cria essências, usadas em muitos glifos.",
   "Dica: os itens dos pedestais não são consumidos."])
Q("arc_aparato", 6, 0, "Aparato de Encantamento", "ars_nouveau:enchanting_apparatus", "ars_nouveau:enchanting_apparatus", "ars_gerar",
  ["A bancada ritual do Ars: cria equipamentos, ajudantes e encantamentos.",
   "Como: ponha o núcleo arcano junto à base e pedestais com os ingredientes até 3 blocos. Clique no aparato com o item central. Mantenha uma jarra com fonte por perto."], "xp:6")
Q("ars_magebloom", 7, -1, "Magebloom", "ars_nouveau:magebloom_fiber", "ars_nouveau:magebloom_fiber*8", "arc_aparato",
  ["A fibra dessa flor é o tecido dos magos.",
   "Como: crie a semente no aparato com uma semente comum e gemas de fonte."])
Q("ars_vestes", 8, -1, "Vestes de Mago", "ars_nouveau:sorcerer_robes", "ars_nouveau:sorcerer_robes", "ars_magebloom",
  ["Armaduras mágicas regeneram mana e aceitam fios com poderes.",
   "Dica: elas têm três níveis. A mesa de alteração encaixa os fios."])
Q("ars_ajudante", 7, 0, "Starbuncle", "ars_nouveau:starbuncle_charm", "ars_nouveau:starbuncle_charm", "arc_aparato",
  ["Uma criatura que leva itens entre baús.",
   "Como: obtenha os fragmentos com um starbuncle selvagem e faça o amuleto no aparato.",
   "Dica: a varinha de domínio define de onde pegar e onde entregar."])
Q("ars_wixie", 8, 0, "Wixie Fabricante", "ars_nouveau:wixie_charm", "ars_nouveau:wixie_charm", "ars_ajudante",
  ["A wixie fabrica sozinha usando os inventários próximos."])
Q("ars_drygmy", 8, 1, "Drygmy", "ars_nouveau:drygmy_charm", "ars_nouveau:drygmy_charm", "ars_ajudante",
  ["Um ajudante para obter itens de criaturas sem combatê-las."])
Q("ars_torre", 7, 1, "Magia Automática", "ars_nouveau:basic_spell_turret", "ars_nouveau:basic_spell_turret", "arc_aparato",
  ["A torre lança um feitiço ao receber redstone. Ela aceita as formas de toque e projétil.",
   "Como: grave o feitiço num pergaminho de feitiço e aplique na torre."])
Q("ars_aprendiz", 7, 2, "Grimório de Mago", "ars_nouveau:apprentice_spell_book", "ars_nouveau:apprentice_spell_book", "arc_aparato",
  ["Libera os glifos de nível 2 e mantém seus feitiços.",
   "Como: melhore o livro de novato com obsidiana, 3 diamantes, 2 blocos de quartzo e 2 varas de blaze."], "xp:8")
Q("ars_ritual", 8, 2, "Rituais", "ars_nouveau:ritual_brazier", "ars_nouveau:ritual_brazier", "ars_aprendiz",
  ["O braseiro executa rituais de efeito amplo, usando tábuas rituais."])
Q("ars_quimera", 9, 2, "A Quimera", "ars_nouveau:wilden_tribute", "ars_nouveau:wilden_tribute", "ars_ritual",
  ["Um chefe forte e destrutivo.",
   "Como: no ritual de invocação Wilden, acrescente espinho, chifre e asa Wilden. Leve o tributo que ele deixa.",
   "Atenção: lute longe da sua base."], "xp:15")
Q("arc_arquimago", 10, 2, "Arquimago", "ars_nouveau:archmage_spell_book", "ars_nouveau:archmage_spell_book", "ars_quimera",
  ["O grimório máximo, com glifos de nível 3. Vale para o troféu de Arcanista.",
   "Como: 3 pérolas do End, 2 esmeraldas, totem da imortalidade, estrela do Nether e tributo Wilden."])
Q("ars_varinha", 7, -2, "Varinha", "ars_nouveau:wand", "ars_nouveau:wand", "arc_aparato",
  ["Guarda um feitiço pronto e dispara como projétil acelerado.",
   "Como: grave na mesa do escriba um feitiço sem forma."])
Q("ars_estoque", 8, -2, "Atril de Armazenamento", "ars_nouveau:storage_lectern", "ars_nouveau:storage_lectern", "arc_aparato",
  ["Acesso mágico a vários baús num só lugar.", "Como: atril + 4 baús no aparato."], "xp:4")

# ====================================================================== IRON'S SPELLS
C("Ferro", "Magia", "Iron's Spells", "irons_spellbooks:gold_spell_book")

Q("irn_essencia", 0, 0, "Essência Arcana", "irons_spellbooks:arcane_essence", "irons_spellbooks:arcane_essence*8", "",
  ["A matéria-prima do Iron's. Explorar é o melhor caminho.",
   "Como: procure em baús de estruturas: masmorras, bibliotecas, cidades antigas, Nether e End."])
Q("irn_livro", 1, 0, "Seu Livro", "irons_spellbooks:copper_spell_book", "irons_spellbooks:copper_spell_book", "irn_essencia",
  ["O livro de feitiços vai num espaço próprio de acessório (Curios) e guarda feitiços para lançar.",
   "Como: cobre, papel e linha."])
Q("arc_ferro", 2, 0, "Mesa de Inscrição", "irons_spellbooks:inscription_table", "irons_spellbooks:inscription_table", "irn_livro",
  ["Aqui você passa feitiços de pergaminhos para o livro.",
   "Dica: encontre pergaminhos nos baús. Eles também podem ser lançados direto."])
Q("irn_cajado", 2, -1, "Cajado", "irons_spellbooks:graybeard_staff", "irons_spellbooks:graybeard_staff", "irn_livro",
  ["Um cajado serve para conjurar e melhora sua magia.", "Como: essência arcana, pá de madeira e ferro."])
Q("irn_tinta", 3, 0, "Tintas", "irons_spellbooks:common_ink", "irons_spellbooks:common_ink", "arc_ferro",
  ["Tintas determinam a raridade dos pergaminhos que você cria."])
Q("irn_caldeirao", 4, 0, "Caldeirão do Alquimista", "irons_spellbooks:alchemist_cauldron", "irons_spellbooks:alchemist_cauldron", "irn_tinta",
  ["Prepara tintas melhores.",
   "Como: refine a tinta com cobre, depois ferro, ouro e ametista para subir de raridade. O EMI mostra cada passo.",
   "Dica: o caldeirão pede essência de brasa. Ela vem de estruturas perigosas do mod e de um chefe de fogo."])
Q("irn_forja", 4, 1, "Forja de Pergaminhos", "irons_spellbooks:scroll_forge", "irons_spellbooks:scroll_forge", "irn_tinta",
  ["Crie os pergaminhos que quiser, sem depender da sorte.",
   "Como: tinta, papel e um item de foco da escola de magia."], "xp:5")
Q("irn_tecido", 3, 2, "Tecido Mágico", "irons_spellbooks:magic_cloth", "irons_spellbooks:magic_cloth*4", "irn_essencia",
  ["Base de livros e vestes melhores.", "Como: 8 essências arcanas em volta de uma lã."])
Q("arc_bigorna", 5, 1, "Bigorna Arcana", "irons_spellbooks:arcane_anvil", "irons_spellbooks:arcane_anvil", "irn_forja",
  ["Aprimora pergaminhos e infunde equipamentos.", "Como: blocos de ametista, diamante, ardósia polida e uma bigorna."])
Q("irn_ouro", 5, 2, "Livro de Aprendiz", "irons_spellbooks:gold_spell_book", "irons_spellbooks:gold_spell_book", "irn_tecido",
  ["Mais espaço para feitiços.", "Como: ouro, essência arcana e couro de hoglin (Nether)."])
Q("arc_grimorio", 6, 2, "Grande Grimório", "irons_spellbooks:diamond_spell_book", "irons_spellbooks:diamond_spell_book", "irn_ouro",
  ["Vale para o troféu de Arcanista.", "Como: diamantes, couro de hoglin, tecido mágico e um livro encantado."])
Q("irn_bussola", 3, -2, "Bússola do Viajante", "irons_spellbooks:wayward_compass", "irons_spellbooks:wayward_compass", "irn_essencia",
  ["Aponta para um lugar perigoso e cheio de segredos.", "Como: essência arcana, ferro e lanterna das almas."])
Q("irn_catacumbas", 4, -2, "As Catacumbas", "minecraft:skeleton_skull", "struct:irons_spellbooks:catacombs", "irn_bussola",
  ["Siga a bússola. Lá dentro há um chefe, o Rei Morto.", "Atenção: vá com armadura boa e comida."], "xp:15")

# ====================================================================== EXPLORADOR
C("Explorador", "Mundo", "Explorador", "naturescompass:naturescompass")

Q("exp_bussola", 0, 0, "Rumo ao Desconhecido", "naturescompass:naturescompass", "naturescompass:naturescompass", "",
  ["A Bússola da Natureza localiza biomas, inclusive os do Terralith.", "Como: bússola cercada de mudas e troncos."])
Q("exp_estruturas", 1, -1, "Caçador de Ruínas", "explorerscompass:explorerscompass", "explorerscompass:explorerscompass", "exp_bussola",
  ["A Bússola do Explorador localiza estruturas.", "Como: bússola, teias e tijolos de pedra rachados."])
Q("exp_vila", 1, 0, "Civilização", "minecraft:bell", "struct:#minecraft:village", "exp_bussola",
  ["Encontre uma vila: comércio, comida e um bom ponto de apoio."])
Q("exp_waystone", 2, 0, "Rede de Viagem", "waystones:waystone", "waystones:waystone", "exp_vila",
  ["Waystones ativadas permitem viajar entre si.",
   "Como: pedra de teleporte (ametista, pérolas do End e esmeralda) com tijolos de pedra e obsidiana.",
   "Dica: algumas já aparecem pelo mundo. Clique para registrá-las."])
Q("exp_pergaminho", 3, 0, "Volta de Emergência", "waystones:warp_scroll", "waystones:warp_scroll*2", "exp_waystone",
  ["Um pergaminho leva você de volta a uma waystone conhecida. Leve um nas expedições."])
Q("exp_saque", 2, -1, "Saque para Todos", "minecraft:chest", "check", "exp_estruturas",
  ["Com o Lootr, cada jogador recebe o próprio saque nos baús de estruturas.",
   "Dica: não precisa quebrá-los. Deixe-os para os amigos."])
Q("exp_artefato", 3, -1, "Artefatos", "artifacts:everlasting_beef", "check", "exp_saque",
  ["Artefatos são acessórios raros com poderes, usados nos espaços Curios.",
   "Como: procure em estruturas. Cuidado com baús que mordem: são mímicos.",
   "Confirme quando achar o primeiro."], "xp:8")
Q("exp_mina", 1, 1, "Minas Profundas", "minecraft:rail", "struct:#minecraft:mineshaft", "exp_bussola",
  ["As minas foram refeitas e variam conforme o bioma."])
Q("exp_masmorra", 2, 1, "Masmorras", "minecraft:mossy_cobblestone", "struct:betterdungeons:zombie_dungeon", "exp_mina",
  ["Masmorras ampliadas têm geradores e bons saques. Ache uma masmorra de zumbis.", "Atenção: leve tochas e escudo."])
Q("exp_monumento", 2, 2, "Sob as Ondas", "minecraft:prismarine", "struct:betteroceanmonuments:ocean_monument", "exp_mina",
  ["O monumento oceânico é uma fortaleza submersa.", "Dica: leve respiração aquática."], "xp:10")
Q("exp_fortaleza", 3, 1, "Olho do Fim", "minecraft:ender_eye", "struct:betterstrongholds:stronghold", "exp_masmorra",
  ["Siga os olhos do End até a fortaleza, onde fica o portal.", "Como: olhos usam pérolas do End e pó de blaze."], "xp:8")
Q("exp_nether", 1, 3, "Atravessar o Véu", "minecraft:obsidian", "dim:minecraft:the_nether", "exp_bussola",
  ["O Nether guarda blazes, quartzo e materiais para tecnologia e magia."])
Q("exp_fortaleza_nether", 2, 3, "Fortaleza Infernal", "minecraft:nether_bricks", "struct:betterfortresses:fortress", "exp_nether",
  ["Blazes vivem aqui: essenciais para o queimador do Create e as poções."], "xp:8")
Q("exp_antiga", 2, 4, "Cidade Antiga", "minecraft:sculk", "struct:minecraft:ancient_city", "exp_nether",
  ["Saque valioso no escuro profundo.", "Atenção: ande agachado. Não enfrente o Warden."], "xp:15", opcional=True)
Q("exp_end", 4, 1, "Além do Fim", "minecraft:end_stone", "dim:minecraft:the_end minecraft:end_stone", "exp_fortaleza",
  ["Chegue ao End e guarde pedra do End. Vale para o troféu de Explorador.",
   "Dica: depois do dragão, as ilhas distantes têm cidades do End."])

# ====================================================================== ARQUITETO
C("Arquiteto", "Construcao", "Arquiteto", "rechiseled:chisel")

Q("arq_cinzel", 0, 0, "Mãos à Obra", "rechiseled:chisel", "rechiseled:chisel", "",
  ["O cinzel troca a aparência de blocos sem gastar material.",
   "Como: ferro + graveto. Abra o cinzel e escolha a variação."])
Q("arq_copycat", 1, 0, "Formas Livres", "copycats:copycat_slab", "copycats:copycat_slab*8", "arq_cinzel",
  ["Blocos copycat imitam a textura de qualquer bloco em formatos especiais.",
   "Como: faça no cortador de pedra com zinco. Depois clique na peça com o bloco que quer copiar.",
   "Dica: são ótimos para deixar aeronaves bonitas."])
Q("arq_deco", 1, -1, "Estilo Industrial", "create:industrial_iron_block", "create:industrial_iron_block*16", "arq_cinzel",
  ["Ferro industrial e o Create: Deco trazem grades, passarelas e luminárias de fábrica.",
   "Dica: digite @createdeco no EMI para ver tudo."])
Q("arq_mobilia", 1, 1, "Sala de Estar", "handcrafted:oak_chair", "handcrafted:oak_chair handcrafted:oak_table", "arq_cinzel",
  ["O Handcrafted mobilia sua casa.", "Dica: digite @handcrafted no EMI. O martelo do mod muda o visual de várias peças."])
Q("arq_macaw", 2, -1, "Portas, Janelas e Telhados", "minecraft:oak_door", "check", "arq_cinzel",
  ["Os mods Macaw's trazem portas, janelas, telhados, pontes, cercas e móveis.",
   "Como: digite @mcw no EMI. Confirme quando usar uma peça numa construção."], "xp:4")
Q("arq_globo", 2, 1, "O Mundo na Estante", "supplementaries:globe", "supplementaries:globe", "arq_mobilia",
  ["O Supplementaries enche a casa de detalhes úteis, de globos a placas e cordas."])
Q("arq_cordas", 3, 1, "Cordas e Roldanas", "supplementaries:rope", "supplementaries:rope*8", "arq_mobilia",
  ["Cordas servem para descer penhascos e decorar.", "Como: linha ou linho."])
Q("arq_planta", 2, 0, "A Planta", "create:schematic_and_quill", "create:schematic_and_quill create:schematic_table", "arq_copycat",
  ["Salve uma construção como esquema para repetir quando quiser.",
   "Como: com o esquema e pena, marque dois cantos e salve. Carregue o arquivo na mesa de esquemas."])
Q("arq_canhao", 3, 0, "Mestre de Obras", "create:schematicannon", "create:schematicannon", "arq_planta",
  ["O canhão constrói seu esquema sozinho. Vale para o troféu de Arquiteto.",
   "Como: encoste um baú com os materiais, coloque o esquema e abasteça com pólvora."])
Q("arq_megatocha", 0, 2, "Megatocha", "torchmaster:megatorch", "torchmaster:megatorch", "arq_cinzel", [], "xp:3 minecraft:torch*32")

# ====================================================================== COZINHA
C("Cozinha", "Mundo", "Cozinha e Fazenda", "farmersdelight:cooking_pot")

Q("coz_faca", 0, 0, "Faca de Cozinha", "farmersdelight:flint_knife", "farmersdelight:flint_knife", "",
  ["Facas colhem palha da grama e rendem cortes extras de animais.", "Como: sílex + graveto."])
Q("coz_palha", 1, 0, "Palha", "farmersdelight:straw", "farmersdelight:straw*8", "coz_faca",
  ["Corte grama, trigo ou arroz com a faca."])
Q("coz_tabua", 1, 1, "Tábua de Corte", "farmersdelight:cutting_board", "farmersdelight:cutting_board", "coz_faca",
  ["Corta ingredientes.", "Como: coloque o item e clique com a ferramenta certa."])
Q("arq_cozinha", 2, 1, "Panela no Fogo", "farmersdelight:cooking_pot", "farmersdelight:cooking_pot", "coz_tabua",
  ["A panela prepara refeições que valem muito mais que comida simples.",
   "Como: precisa de calor embaixo, como fogueira ou fogão. Pratos pedem tigela para servir."])
Q("coz_fogao", 3, 1, "Fogão", "farmersdelight:stove", "farmersdelight:stove farmersdelight:skillet", "arq_cozinha",
  ["O fogão aquece a panela. A frigideira cozinha perto do calor, até na mão."])
Q("coz_composto", 2, 0, "Solo Rico", "farmersdelight:organic_compost", "farmersdelight:organic_compost*4", "coz_palha",
  ["O composto vira solo rico com o tempo, e as plantas crescem melhor.",
   "Dica: sol, água e cogumelos por perto aceleram."])
Q("coz_cultivos", 3, 0, "Novas Culturas", "farmersdelight:tomato", "check", "coz_composto",
  ["Há cebola, repolho, tomate e arroz selvagens pelo mundo.",
   "Dica: arroz cresce em água rasa; tomates sobem em cordas. A colheita por clique direito replanta sozinha."])
Q("coz_automacao", 4, 1, "Cozinha Industrial", "create:mechanical_arm", "check", "coz_fogao",
  ["Com o Create: Central Kitchen, máquinas do Create trabalham com a cozinha.",
   "Dica: use braços, aplicadores e esteiras. Confirme depois de automatizar uma receita."], "xp:6")
