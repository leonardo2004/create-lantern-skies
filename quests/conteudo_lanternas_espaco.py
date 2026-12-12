# ====================================================================== LANTERNAS: O CHAMADO
C("Lanternas", "Lanternas", "Lanternas: O Chamado", "createlanterns:power_ring")

Q("lan_chamado", 0, 0, "O Anel Escolhe", "createlanterns:power_ring", "check", "",
  ["Aqui não se fabrica anel: ele vem até quem demonstra a emoção da sua luz.",
   "Como: suas ações no jogo somam pontos. Cada coluna ao lado é uma cor; escolha por onde começar.",
   "Dica: repetir a mesma ação rende cada vez menos. Variar rende mais.",
   "Dica: aperte J para abrir o Spectral Hub e ver quanto falta em cada cor e quais ações dão pontos."])
Q("lan_sinais", 1, 0, "Sussurros e Sonhos", "minecraft:clock", "check", "",
  ["A luz percebe você aos poucos: primeiro um sussurro, depois um sonho ao dormir e por fim o anel.",
   "Atenção: por padrão há dias de jogo entre as etapas. O anel espera sua resposta por pouco tempo.",
   "Pontos numa luz tiram um pouco da oposta."])
Q("lan_anel", 2, 0, "Escolhido", "createlanterns:power_ring", "adv:anel", "",
  ["Um anel de qualquer cor aceitou você. A conquista é entregue quando ele está no seu dedo."], "xp:15", tamanho=1.6)

# cor: (nome, emocao, como somar pontos, extra)
CORES_LUZ = [
 ("green", "Verde", "Vontade", "Vença quando estiver quase caindo, derrube criaturas poderosas, aguente a noite e lute em desvantagem.", "Defender uma vila numa invasão também pesa muito."),
 ("yellow", "Amarelo", "Medo", "Ataque pelas sombras, faça muitas vítimas e persiga quem foge.", "O medo também se alimenta de crueldades contra indefesos."),
 ("red", "Vermelho", "Raiva", "Vingue um companheiro ou um aldeão, lute em sequência e derrote capitães de saqueadores.", "Lutar de mãos vazias, ferido ou em chamas alimenta a fúria."),
 ("orange", "Laranja", "Ganância", "Acumule ouro, diamante e netherite, saqueie baús e lucre.", "Desenterrar e pescar tesouros também conta."),
 ("blue", "Azul", "Esperança", "Cure um aldeão zumbi, resgate quem precisa, vença invasões e ilumine o escuro.", "Plantar e construir um golem protetor também ajudam."),
 ("indigo", "Índigo", "Compaixão", "Cuide dos outros: presenteie, liberte criaturas, conserte golens e faça gentilezas.", "Cuidar com constância vale mais que um único gesto."),
 ("violet", "Violeta", "Amor", "Dome, crie e nomeie animais, ande acompanhado e defenda seus companheiros.", "Dar uma flor ou vestir um companheiro também conta."),
 ("white", "Branco", "Vida", "Cure, plante, faça crescer, composte, cuide de abelhas e escape da morte.", "O branco só escolhe quem carrega os sete anéis, do vermelho ao violeta."),
 ("black", "Negro", "Morte", "A morte nota quem morre, quem quase morre, enfrenta o Wither e volta ao próprio túmulo.", "Exige 4 vezes mais pontos e ao menos uma morte no escuro profundo."),
]
ICONE_COR = {c: ("createlanterns:power_ring" if c == "green" else f"createlanterns:{c}_power_ring") for c, *_ in CORES_LUZ}
for n, (cor, nome, emocao, como, extra) in enumerate(CORES_LUZ):
    col = n - 3
    Q(f"cor_{cor}_via", col, 2, f"{emocao}: o Caminho {nome}", ICONE_COR[cor], "check", "",
      [f"A luz {nome.lower()} responde à emoção: {emocao.lower()}.", f"Como: {como}", f"Dica: {extra}",
       "Confirme quando decidir seguir este caminho. Você pode seguir vários."])
    Q(f"cor_{cor}_anel", col, 3.5, f"Anel {nome}", ICONE_COR[cor], f"adv:cor_{cor}", f"cor_{cor}_via",
      [f"Use o anel {nome.lower()}. A quest se completa sozinha quando ele está no seu dedo."],
      "xp:15", forma="hexagon", opcional=True)

Q("lan_dois", 4, 0, "Segundo Anel", "minecraft:gold_ingot", "check", "lan_anel",
  ["Você pode usar dois anéis na mesma mão. Eles dividem a carga, e a tecla de poder usa o selecionado.",
   "Com os dois acesos, as duas luzes funcionam e uma afeta a outra.",
   "Dica: um segundo anel da mesma cor exige muito mais pontos."])
Q("lan_espectro", 5, 0, "Interações do Espectro", "createlanterns:blue_power_ring", "check", "",
  ["Luzes se afetam: nos seus dois anéis ou em aliados a até 16 blocos com o anel aceso. Mobs não contam.",
   "Força: Azul e Verde +25% cada; Índigo e Violeta +15%. Azul enfraquece Vermelho em 25%.",
   "Vermelho/Violeta, Laranja/Índigo e Amarelo/Azul: -25% cada. Preto e Branco: -50% cada.",
   "Carga (deste modpack): o Azul recarrega o Verde; Índigo e Violeta se recarregam devagar."])
Q("lan_esperanca", 0, 5.5, "Vontade com Esperança", "createlanterns:blue_power_ring", "adv:cor_green adv:cor_blue", "",
  ["A dupla mais famosa: o azul carrega o verde, e ambos ficam mais fortes.",
   "Como: use os dois anéis. Em grupo, basta um amigo azul com o anel aceso por perto.",
   "Dica: a carga do verde sobe cerca de 0,5% por segundo."], "xp:20", forma="gear", tamanho=1.5, opcional=True)
Q("lan_tribo", 2, 5.5, "Compaixão e Amor", "createlanterns:violet_power_ring", "adv:cor_indigo adv:cor_violet", "",
  ["Índigo e violeta se fortalecem em 15% e se recarregam devagar."], "xp:20", forma="gear", tamanho=1.5, opcional=True)

# ====================================================================== LANTERNAS: PODER E RECARGA
C("LanternasPoder", "Lanternas", "Lanternas: Poder e Recarga", "createlanterns:power_core")

Q("lan_energia", 0, 0, "Carga do Anel", "minecraft:redstone", "check", "",
  ["Acender o anel e usar poderes gasta carga. Parado, ele recupera só uma pequena reserva.",
   "Há três saídas: lanterna, Bateria Central abastecida ou uma luz amiga (veja Interações).",
   "Neste modpack, a Bateria Central recarrega anéis e lanternas em qualquer dimensão.",
   "Como: a luz líquida de cada cor é feita com rochas da Lua. Siga as colunas abaixo."])
Q("lan_voar", -2, 0, "Primeiro Voo", "minecraft:feather", "check", "",
  ["Com o anel aceso você voa, e o voo tem marchas de velocidade.",
   "Como: veja e ajuste as teclas do Create: Lanterns em Opções > Controles.",
   "Atenção: bater em alta velocidade causa dano e abre crateras."])
Q("lan_construtos", -1, 0, "Luz Sólida", "createlanterns:hard_light", "check", "",
  ["O anel cria construtos: estruturas de luz que você desenha, guarda e invoca por uma roda de seleção.",
   "Dica: quanto mais força emocional, mais blocos e mais construtos ao mesmo tempo."], "xp:5")
Q("lan_traje", 1, 0, "O Anel É um Traje", "rocketnautics:space_helmet", "check", "",
  ["Nos mundos do Create Cosmonautics, o próprio Create: Lanterns dá suporte de vida a quem usa o anel.",
   "Atenção: não conte só com o anel. Leve um capacete espacial e uma fonte de ar de reserva."])
Q("lan_lanterna", 2, 0, "A Lanterna", "createlanterns:power_battery", "createlanterns:power_battery", "",
  ["A lanterna guarda energia da sua luz. Ela começa vazia. Esta quest usa a verde; as outras cores estão abaixo.",
   "Como: ouro, vidro tingido, olho do End e o bloco-chave da cor (esmeralda para a verde)."])
Q("lan_nucleo", 3, 0, "Núcleo de Poder", "createlanterns:power_core", "createlanterns:power_core", "",
  ["O coração da Bateria Central. Ela recarrega lanternas e anéis ao redor, acende queimadores de blaze e ainda gira máquinas.",
   "Como: blocos de latão, 4 mecanismos de precisão e um sinalizador.",
   "Dica: os óculos de engenheiro mostram a peça que falta. A bateria pequena pede 1 tanque cheio da luz líquida da sua cor."], "xp:20")
Q("lan_arsenal", 4, 0, "Arsenal Mecânico", "createlanterns:laser_cell", "createlanterns:laser_cell*4", "",
  ["O mod também traz armas movidas pelo Create: rifle laser e luva de boxe.",
   "Como: células são a munição, feitas em montagem em sequência.",
   "Dica: abra o Ponder do rifle: ele precisa de suporte, engrenagem própria, pelo menos 32 RPM e redstone."], "xp:6")
Q("lan_rifle", 5, -0.5, "Rifle Laser", "createlanterns:laser_rifle", "createlanterns:laser_rifle", "lan_arsenal",
  ["Uma torre de laser para defender sua base ou sua nave.", "Como: suporte de arma, engrenagem de arma e rifle em linha. O eixo entra por trás."], "xp:5", opcional=True)
Q("lan_luva", 5, 0.5, "Luva de Boxe", "createlanterns:boxing_glove", "createlanterns:boxing_glove", "lan_arsenal",
  ["Um soco mecânico acionado por redstone.", "Como: suporte, engrenagem e luva, com pelo menos 16 RPM."], "xp:5", opcional=True)

# cor: (nome, bloco da lanterna, material do planeta, planeta, item da cor)
RECARGA = [
 ("green", "Verde", "bloco de esmeralda", "Minério de desh cru", "da Lua", "esmeralda"),
 ("white", "Branca", "lanterna do mar", "Minério de desh cru", "da Lua", "bloco de quartzo"),
 ("red", "Vermelha", "bloco de redstone", "Ostrum cru", "de Marte", "bloco de redstone"),
 ("orange", "Laranja", "bloco de cobre", "Ostrum cru", "de Marte", "bloco de cobre"),
 ("yellow", "Amarela", "pedra luminosa", "Calorita crua", "de Vênus", "lingote de ouro"),
 ("black", "Negra", "catalisador de sculk", "Pedregulho de Mercúrio", "", "fragmento de eco"),
 ("blue", "Azul", "bloco de lápis-lazúli", "Pedregulho de Glácio", "", "bloco de lápis-lazúli"),
 ("indigo", "Índigo", "obsidiana chorona", "Pedregulho de Glácio", "", "obsidiana chorona"),
 ("violet", "Violeta", "bloco de ametista", "Pedregulho de Glácio", "", "bloco de ametista"),
]
for n, (cor, nome, bloco, material, onde, chave) in enumerate(RECARGA):
    col = n - 3
    lanterna = "createlanterns:power_battery" if cor == "green" else f"createlanterns:{cor}_power_battery"
    if cor != "green":
        Q(f"bat_{cor}", col, 2, f"Lanterna {nome}", lanterna, lanterna, "",
          [f"A lanterna da luz {nome.lower()}.", f"Como: ouro, vidro da cor, olho do End e {bloco}."], "xp:5", opcional=True)
    Q(f"luz_{cor}", col, 3.5, f"Luz Líquida {nome}", f"createlanterns:{cor}_liquid_light_bucket", f"createlanterns:{cor}_liquid_light_bucket", "",
      [f"Combustível da Bateria Central {nome.lower()}.",
       f"Como: no misturador aquecido, junte {material.lower()} {onde}".rstrip() + f", {chave}, pó de pedra luminosa e água.",
       "Dica: cada receita faz meio balde. Recolha com um balde no tanque."], "xp:8", opcional=True)
Q("lan_central", 1, 5.5, "Bateria Central", "createlanterns:power_core", "check", "lan_nucleo",
  ["Monte a estrutura em volta do núcleo e encha o tanque de cima com a luz líquida da cor dela.",
   "Dica: ela repõe a própria carga com o tempo. Instale perto da oficina.",
   "Confirme quando os óculos mostrarem a bateria montada."], "xp:25", forma="gear", tamanho=1.8)

# ====================================================================== COSMONAUTICS
C("Cosmos", "Espaco", "Cosmonautics: Rumo às Estrelas", "rocketnautics:rocket_thruster")

Q("ml_viagem", 0, 0, "Rumo ao Espaço", "rocketnautics:rocket_thruster", "dim:rocketnautics:deep_space", "",
  ["No Create Cosmonautics você viaja voando de verdade: não há menu de destinos.",
   "Como: suba muito alto, numa nave com propulsores ou com um anel de poder. No espaço, voe até o planeta que escolher.",
   "A Lua e os mundos das Lanternas, como Oa, ficam todos nesse mesmo espaço.",
   "Atenção: o mod está em beta. Faça cópia do mundo antes da primeira viagem."], "xp:15", tamanho=1.8, forma="hexagon")
Q("ml_propulsor", -2, 0, "Propulsão", "rocketnautics:rocket_thruster", "rocketnautics:rocket_thruster*2", "",
  ["Propulsores empurram naves montadas com o montador físico.", "Dica: veja combustível e montagem no EMI e no Ponder (segure a tecla de ponderar sobre o item)."])
Q("cs_booster", -3, -1.5, "Mais Empuxo", "rocketnautics:booster_thruster", "rocketnautics:booster_thruster", "",
  ["Um propulsor auxiliar para tirar naves pesadas do chão.", "Dica: leia o Ponder antes de montar."], "xp:8", opcional=True)
Q("cs_vetor", -3, 0, "Direção", "rocketnautics:vector_thruster", "rocketnautics:vector_thruster", "",
  ["Um propulsor vetorial ajuda a apontar a nave.", "Dica: teste manobras perto do chão primeiro."], "xp:8", opcional=True)
Q("cs_rcs", -3, 1.5, "Ajuste Fino", "rocketnautics:rcs_thruster", "rocketnautics:rcs_thruster*4", "",
  ["Pequenos propulsores para correções no espaço.", "Dica: distribua em lados opostos da nave."], "xp:8", opcional=True)
Q("cs_estabilizador", -2, 1.5, "Estabilidade", "rocketnautics:magnetic_stabilizer", "rocketnautics:magnetic_stabilizer", "",
  ["Quando energizado, reduz o giro descontrolado da nave."], "xp:8", opcional=True)
Q("cs_separador", -2, -1.5, "Estágios", "rocketnautics:separator", "rocketnautics:separator", "",
  ["Um separador permite soltar partes da nave durante a viagem.", "Dica: veja o Ponder para entender o que fica de cada lado."], "xp:8", opcional=True)
Q("ml_titanio", 0, -2.5, "Titânio", "rocketnautics:titanium_ingot", "rocketnautics:titanium_ingot*8", "",
  ["O metal leve da engenharia espacial.", "Como: minere titânio no mundo normal e triture ou funda. Veja as rotas no EMI.",
   "Atenção: minérios novos só surgem em terreno ainda não gerado."])
Q("cs_liga", 1.5, -2.5, "Liga de Titânio", "rocketnautics:titanium_alloy", "rocketnautics:titanium_alloy*4", "ml_titanio",
  ["Para peças mais exigentes.", "Como: veja a receita no EMI."], "xp:8", opcional=True)
Q("ml_capacete", 0, 2.5, "Capacete Espacial", "rocketnautics:space_helmet", "rocketnautics:space_helmet", "",
  ["Permite respirar no espaço e debaixo d'água.", "Atenção: o capacete sozinho não basta. Ele precisa de uma fonte de ar pressurizado, como um tanque de ar do Create.",
   "Com um anel de poder aceso, o próprio Lanterns cuida do suporte de vida."])
Q("cs_jetpack", 1.5, 2.5, "Mochila a Jato", "rocketnautics:jetpack", "rocketnautics:jetpack", "",
  ["Voo pessoal. Neste modpack, F4 liga os sistemas e o Espaço dá impulso vertical.",
   "Como: abasteça com um balde de lava usando Alt e clique, ou pelo bico dosador do Create.",
   "Dica: ela também fornece ar pressurizado, gastando combustível aos poucos."], "xp:10")
Q("cs_pernas", 3, 2.5, "Propulsores de Perna", "rocketnautics:copper_leg_thrusters", "rocketnautics:copper_leg_thrusters", "",
  ["Liberam voo e amortecimento usando ar pressurizado. Neste modpack, a tecla X liga o amortecimento.",
   "Dica: rendem o dobro na água e o quádruplo no espaço."], "xp:10", opcional=True)
Q("cs_botas", 4.5, 2.5, "Botas Âncora", "rocketnautics:copper_anchor_boots", "rocketnautics:copper_anchor_boots", "",
  ["Dão uma gravidade fraca sobre blocos: você anda no espaço como em terra firme."], "xp:8", opcional=True)
Q("cs_lua", 2.5, 0, "Um Pequeno Passo", "rocketnautics:lunar_regolith", "dim:rocketnautics:moon", "ml_viagem",
  ["Pouse na Lua.", "Como: no espaço, voe até ela e desça. Planeje o pouso e a volta antes de partir.",
   "Atenção: não há ar. Leve proteção, fonte de ar, blocos, comida e um jeito de frear a queda."], "xp:30", forma="hexagon", tamanho=1.8)
Q("cs_amostras", 4.5, 0, "Amostras Lunares", "rocketnautics:lunar_aged_basalt",
  "rocketnautics:lunar_shattered_regolith*16 rocketnautics:lunar_fragmented_rock*16", "cs_lua",
  ["A rocha da Lua vale ouro para os Lanternas.",
   "Como: minere o regolito e a rocha lunar. Eles entram nas receitas de luz líquida, junto do item de cada cor, pó de pedra luminosa e água no misturador aquecido do Create.",
   "Dica: regolito solto e basalto antigo também são usados em algumas cores."], "xp:15")
Q("cs_satelite", 1.5, -1.2, "Sputnik", "rocketnautics:sputnik", "rocketnautics:sputnik", "",
  ["Uma homenagem ao primeiro satélite.", "Dica: leia o Ponder para descobrir o que ele faz."], "xp:8", opcional=True)
