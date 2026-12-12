# ====================================================================== LANTERNAS: O CHAMADO
C("Lanternas", "Lanternas", "Lanterns: The Calling", "createlanterns:power_ring")

Q("lan_chamado", 0, 0, "The Ring Chooses", "createlanterns:power_ring", "check", "",
  [])
Q("lan_sinais", 1, 0, "Whispers and Dreams", "minecraft:clock", "check", "",
  [])
Q("lan_anel", 2, 0, "Chosen", "createlanterns:power_ring", "adv:anel", "",
  [], "xp:15", tamanho=1.6)

# colour: (name, emotion, how to earn points, extra)
CORES_LUZ = [
 ("green", "Verde", "Vontade", "", ""),
 ("yellow", "Amarelo", "Medo", "", ""),
 ("red", "Vermelho", "Raiva", "", ""),
 ("orange", "Laranja", "", "", ""),
 ("blue", "Azul", "", "", ""),
 ("indigo", "Índigo", "", "", ""),
 ("violet", "Violeta", "Amor", "", ""),
 ("white", "Branco", "Vida", "", ""),
 ("black", "Negro", "Morte", "", ""),
]
ICONE_COR = {c: ("createlanterns:power_ring" if c == "green" else f"createlanterns:{c}_power_ring") for c, *_ in CORES_LUZ}
for n, (cor, nome, emocao, como, extra) in enumerate(CORES_LUZ):
    col = n - 3
    Q(f"cor_{cor}_via", col, 2, f"{emocao}: o Caminho {nome}", ICONE_COR[cor], "check", "",
      ["", f"Como: {como}", f"Dica: {extra}",
       ""])
    Q(f"cor_{cor}_anel", col, 3.5, f"Anel {nome}", ICONE_COR[cor], f"adv:cor_{cor}", f"cor_{cor}_via",
      [f"Use o anel {nome.lower()}"""],
      "xp:15", forma="hexagon", opcional=True)

Q("lan_dois", 4, 0, "A Second Ring", "minecraft:gold_ingot", "check", "lan_anel",
  [])
Q("lan_espectro", 5, 0, "Spectrum Interactions", "createlanterns:blue_power_ring", "check", "",
  [])
Q("lan_esperanca", 0, 5.5, "Willpower and Hope", "createlanterns:blue_power_ring", "adv:cor_green adv:cor_blue", "",
  [], "xp:20", forma="gear", tamanho=1.5, opcional=True)
Q("lan_tribo", 2, 5.5, "Compassion and Love", "createlanterns:violet_power_ring", "adv:cor_indigo adv:cor_violet", "",
  [], "xp:20", forma="gear", tamanho=1.5, opcional=True)

# ====================================================================== LANTERNAS: PODER E RECARGA
C("LanternasPoder", "Lanternas", "Lanterns: Power and Recharge", "createlanterns:power_core")

Q("lan_energia", 0, 0, "Ring Charge", "minecraft:redstone", "check", "",
  [])
Q("lan_voar", -2, 0, "First Flight", "minecraft:feather", "check", "",
  [])
Q("lan_construtos", -1, 0, "Solid Light", "createlanterns:hard_light", "check", "",
  [], "xp:5")
Q("lan_traje", 1, 0, "The Ring Is a Suit", "rocketnautics:space_helmet", "check", "",
  [])
Q("lan_lanterna", 2, 0, "The Lantern", "createlanterns:power_battery", "createlanterns:power_battery", "",
  [])
Q("lan_nucleo", 3, 0, "Power Core", "createlanterns:power_core", "createlanterns:power_core", "",
  [], "xp:20")
Q("lan_arsenal", 4, 0, "Mechanical Arsenal", "createlanterns:laser_cell", "createlanterns:laser_cell*4", "",
  [], "xp:6")
Q("lan_rifle", 5, -0.5, "Laser Rifle", "createlanterns:laser_rifle", "createlanterns:laser_rifle", "lan_arsenal",
  [], "xp:5", opcional=True)
Q("lan_luva", 5, 0.5, "Boxing Glove", "createlanterns:boxing_glove", "createlanterns:boxing_glove", "lan_arsenal",
  [], "xp:5", opcional=True)

# colour: (name, lantern block, planet material, planet, colour item)
RECARGA = [
 ("green", "Verde", "", "", "", "esmeralda"),
 ("white", "Branca", "", "", "", ""),
 ("red", "Vermelha", "", "Ostrum cru", "", ""),
 ("orange", "Laranja", "", "Ostrum cru", "", ""),
 ("yellow", "Amarela", "pedra luminosa", "Calorita crua", "", ""),
 ("black", "Negra", "", "", "", ""),
 ("blue", "Azul", "", "", "", ""),
 ("indigo", "Índigo", "obsidiana chorona", "", "", "obsidiana chorona"),
 ("violet", "Violeta", "", "", "", ""),
]
for n, (cor, nome, bloco, material, onde, chave) in enumerate(RECARGA):
    col = n - 3
    lanterna = "createlanterns:power_battery" if cor == "green" else f"createlanterns:{cor}_power_battery"
    if cor != "green":
        Q(f"bat_{cor}", col, 2, f"Lanterna {nome}", lanterna, lanterna, "",
          ["", ""], "xp:5", opcional=True)
    Q(f"luz_{cor}", col, 3.5, "", f"createlanterns:{cor}_liquid_light_bucket", f"createlanterns:{cor}_liquid_light_bucket", "",
      ["",
       f"Como: no misturador aquecido, junte {material.lower()} {onde}".rstrip() + f", {chave}""",
       ""], "xp:8", opcional=True)
Q("lan_central", 1, 5.5, "Central Power Battery", "createlanterns:power_core", "check", "lan_nucleo",
  [], "xp:25", forma="gear", tamanho=1.8)

# ====================================================================== COSMONAUTICS
C("Cosmos", "Espaco", "Cosmonautics: To the Stars", "rocketnautics:rocket_thruster")

Q("ml_viagem", 0, 0, "Into Space", "rocketnautics:rocket_thruster", "dim:rocketnautics:deep_space", "",
  [], "xp:15", tamanho=1.8, forma="hexagon")
Q("ml_propulsor", -2, 0, "Propulsion", "rocketnautics:rocket_thruster", "rocketnautics:rocket_thruster*2", "",
  [])
Q("cs_booster", -3, -1.5, "More Thrust", "rocketnautics:booster_thruster", "rocketnautics:booster_thruster", "",
  [], "xp:8", opcional=True)
Q("cs_vetor", -3, 0, "Steering", "rocketnautics:vector_thruster", "rocketnautics:vector_thruster", "",
  [], "xp:8", opcional=True)
Q("cs_rcs", -3, 1.5, "Fine Adjustment", "rocketnautics:rcs_thruster", "rocketnautics:rcs_thruster*4", "",
  [], "xp:8", opcional=True)
Q("cs_estabilizador", -2, 1.5, "Stability", "rocketnautics:magnetic_stabilizer", "rocketnautics:magnetic_stabilizer", "",
  [], "xp:8", opcional=True)
Q("cs_separador", -2, -1.5, "Stages", "rocketnautics:separator", "rocketnautics:separator", "",
  [], "xp:8", opcional=True)
Q("ml_titanio", 0, -2.5, "Titanium", "rocketnautics:titanium_ingot", "rocketnautics:titanium_ingot*8", "",
  [])
Q("cs_liga", 1.5, -2.5, "Titanium Alloy", "rocketnautics:titanium_alloy", "rocketnautics:titanium_alloy*4", "ml_titanio",
  [], "xp:8", opcional=True)
Q("ml_capacete", 0, 2.5, "Space Helmet", "rocketnautics:space_helmet", "rocketnautics:space_helmet", "",
  [])
Q("cs_jetpack", 1.5, 2.5, "Space Jetpack", "rocketnautics:jetpack", "rocketnautics:jetpack", "",
  [], "xp:10")
Q("cs_pernas", 3, 2.5, "Leg Thrusters", "rocketnautics:copper_leg_thrusters", "rocketnautics:copper_leg_thrusters", "",
  [], "xp:10", opcional=True)
Q("cs_botas", 4.5, 2.5, "Anchor Boots", "rocketnautics:copper_anchor_boots", "rocketnautics:copper_anchor_boots", "",
  [], "xp:8", opcional=True)
Q("cs_lua", 2.5, 0, "One Small Step", "rocketnautics:lunar_regolith", "dim:rocketnautics:moon", "ml_viagem",
  [], "xp:30", forma="hexagon", tamanho=1.8)
Q("cs_amostras", 4.5, 0, "Lunar Samples", "rocketnautics:lunar_aged_basalt",
  "rocketnautics:lunar_shattered_regolith*16 rocketnautics:lunar_fragmented_rock*16", "cs_lua",
  [], "xp:15")
Q("cs_satelite", 1.5, -1.2, "Sputnik", "rocketnautics:sputnik", "rocketnautics:sputnik", "",
  [], "xp:8", opcional=True)
