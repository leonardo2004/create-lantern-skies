# Quests of the mods added after the first book: Cosmonautics rocket tutorial, Planetary Expansion,
# Create: Nuclear and Create: Deep Seas. Only structure lives here (positions, tasks, dependencies, rewards);
# every text shown in game is in en/17_Cosmos.txt (rocket) and en/26..28_*.txt. Runs after content_routes.py.
# Existing quests are never touched: new ones only depend on them.

# ====================================================================== COSMOS: YOUR FIRST ROCKET
em("Cosmos")
Q("fg_plano", -3, 5, "Rocket Plan", "rocketnautics:rocket_thruster", "check", "eng_voo", [], "xp:5", tamanho=1.8, forma="hexagon")
Q("fg_chapas", -1.5, 5, "Sheets", "rocketnautics:titanium_alloy_sheet",
  "rocketnautics:titanium_sheet*4 rocketnautics:titanium_alloy_sheet*4", "fg_plano", [], "xp:8")
Q("fg_bico", 0, 5, "Titanium Nozzle", "rocketnautics:titanium_nozzle", "rocketnautics:titanium_nozzle", "fg_chapas", [], "xp:8")
Q("fg_propulsor", 1.5, 5, "The Thruster", "rocketnautics:rocket_thruster", "rocketnautics:rocket_thruster", "fg_bico", [], "xp:10")
Q("fg_combustivel", 3, 5, "Fuel", "minecraft:lava_bucket",
  "create:fluid_tank create:mechanical_pump minecraft:lava_bucket", "fg_propulsor", [], "xp:8")
Q("fg_estrutura", 4.5, 5, "The Frame", "simulated:physics_assembler", "check", "fg_combustivel", [], "xp:10")
Q("fg_controle", 4.5, 6.5, "Throttle", "create:rotation_speed_controller", "create:rotation_speed_controller", "fg_estrutura", [], "xp:8")
Q("fg_estabilizar", 3, 6.5, "Keep It Upright", "rocketnautics:magnetic_stabilizer",
  "rocketnautics:magnetic_stabilizer rocketnautics:rcs_thruster*2", "fg_controle", [], "xp:10")
Q("fg_lancar", 1.5, 6.5, "Launch", "rocketnautics:booster_thruster", "check", "fg_estabilizar", [], "xp:40", tamanho=1.8, forma="hexagon")
Q("fg_orbita", 0, 6.5, "Reading Your Orbit", "rocketnautics:space_helmet", "check", "fg_lancar", [], "xp:10")
Q("fg_volta", -1.5, 6.5, "Coming Home", "rocketnautics:copper_leg_thrusters", "check", "fg_orbita", [], "xp:15")

# ====================================================================== PLANETARY EXPANSION
C("Planetas", "Espaco", "Planetary Expansion", "planetary_expansion:warp_drive")
Q("pl_guia", 0, 0, "A Sky Full of Worlds", "planetary_expansion:warp_drive", "check", "ml_viagem", [], "xp:10", tamanho=1.8, forma="hexagon")
Q("pl_traje", 2, 0, "Basic Space Suit", "planetary_expansion:basic_helmet",
  "planetary_expansion:basic_helmet planetary_expansion:basic_chestplate planetary_expansion:basic_leggings planetary_expansion:basic_boots",
  "pl_guia", [], "xp:15")
Q("pl_kits", 2, -1.5, "Survival Kits", "planetary_expansion:cooling_gel",
  "planetary_expansion:cooling_gel planetary_expansion:dust_filter planetary_expansion:chemical_heater", "pl_guia", [], "xp:8")
Q("pl_marte", 4, 0, "Mars", "planetary_expansion:meteorite_fragment", "dim:planetary_expansion:mars", "pl_traje pl_kits", [], "xp:30", tamanho=1.4)
Q("pl_impacto", 4, 1.5, "Impact Armor", "planetary_expansion:impact_chestplate",
  "planetary_expansion:impact_upgrade_template planetary_expansion:impact_chestplate", "pl_marte", [], "xp:20")
Q("pl_venus", 6, 0, "Venus", "planetary_expansion:venusian_sulfur", "dim:planetary_expansion:venus", "pl_marte", [], "xp:30", tamanho=1.4)
Q("pl_perigo", 6, 1.5, "Hazard Armor", "planetary_expansion:hazard_chestplate",
  "planetary_expansion:hazard_upgrade_template planetary_expansion:hazard_chestplate", "pl_venus", [], "xp:20")
Q("pl_thalassa", 8, 0, "Thalassa", "planetary_expansion:lantern_fish", "dim:planetary_expansion:thalassa", "pl_venus", [], "xp:30", tamanho=1.4)
Q("pl_mergulho", 8, 1.5, "Sea Diver Armor", "planetary_expansion:sea_diver_chestplate",
  "planetary_expansion:sea_diver_upgrade_template planetary_expansion:sea_diver_chestplate", "pl_thalassa", [], "xp:20")
Q("pl_ignis", 10, 0, "Ignis", "planetary_expansion:magma_core", "dim:planetary_expansion:ignis", "pl_thalassa", [], "xp:30", tamanho=1.4)
Q("pl_termico", 10, 1.5, "Thermal Suit", "planetary_expansion:thermal_chestplate",
  "planetary_expansion:thermal_upgrade_template planetary_expansion:thermal_chestplate", "pl_ignis", [], "xp:20")
Q("pl_gelo", 12, 0, "The Ice World", "planetary_expansion:cryo_crystal", "dim:planetary_expansion:ice_world", "pl_ignis", [], "xp:30", tamanho=1.4)
Q("pl_glacial", 12, 1.5, "Glacial Armor", "planetary_expansion:glacial_chestplate",
  "planetary_expansion:glacial_upgrade_template planetary_expansion:glacial_chestplate", "pl_gelo", [], "xp:20")
Q("pl_titan", 14, 0, "Titan", "planetary_expansion:tholin_plate", "dim:planetary_expansion:titan", "pl_glacial", [], "xp:40", tamanho=1.4)
Q("pl_metano", 14, 1.5, "Liquid Methane", "planetary_expansion:methane_bucket", "planetary_expansion:methane_bucket", "pl_titan", [], "xp:10", opcional=True)

Q("pl_helio", 4, 3.5, "Helium-3", "planetary_expansion:helium3_crystal", "planetary_expansion:helium3_crystal*4", "cs_lua pl_traje", [], "xp:15")
Q("pl_console", 6, 3.5, "Navigation Console", "planetary_expansion:nav_console", "planetary_expansion:nav_console", "pl_helio", [], "xp:20")
Q("pl_motor", 8, 3.5, "Warp Drive", "planetary_expansion:warp_drive", "planetary_expansion:warp_drive", "pl_console", [], "xp:30", tamanho=1.4)
Q("pl_nucleo", 10, 3.5, "Stellar Warp Core", "planetary_expansion:stellar_warp_core", "planetary_expansion:stellar_warp_core",
  "pl_motor pl_glacial", [], "xp:50", tamanho=1.4)
Q("pl_cerulea", 12, 3.5, "Cerulea", "planetary_expansion:cerulean_crystal", "dim:planetary_expansion:cerulea", "pl_nucleo", [], "xp:60", tamanho=1.8, forma="hexagon")
Q("pl_velo", 14, 3.5, "Velo", "planetary_expansion:velo_dust", "dim:planetary_expansion:velo", "pl_cerulea", [], "xp:30", tamanho=1.4)
Q("pl_fulgor", 12, 5, "Fulgor", "planetary_expansion:fulgurite", "dim:planetary_expansion:fulgor", "pl_cerulea", [], "xp:30", tamanho=1.4)
Q("pl_ferra", 14, 5, "Ferra", "planetary_expansion:ferra_dust", "dim:planetary_expansion:ferra", "pl_cerulea", [], "xp:30", tamanho=1.4)

Q("pl_transportador", 4, 5, "Space Transporter", "planetary_expansion:space_transporter", "planetary_expansion:space_transporter",
  "pl_helio", [], "xp:15", opcional=True)
Q("pl_congelador", 6, 5, "Space Time Freezer", "planetary_expansion:time_freezer", "planetary_expansion:time_freezer",
  "pl_helio", [], "xp:15", opcional=True)
Q("pl_gravidade", 8, 5, "Gravity Generator", "planetary_expansion:gravity_generator", "planetary_expansion:gravity_generator",
  "pl_console", [], "xp:15", opcional=True)
Q("pl_amortecedor", 10, 5, "Inertial Dampener", "planetary_expansion:inertial_dampener_core",
  "planetary_expansion:inertial_dampener_core planetary_expansion:inertial_dampener_casing*4", "pl_motor", [], "xp:15", opcional=True)
maestria("mestre_planetas", "Planetas", 16, 1.5, "Cartographer", "planetary_expansion:warp_drive",
  "pl_marte pl_venus pl_thalassa pl_ignis pl_gelo pl_titan pl_cerulea pl_velo pl_ferra pl_fulgor", 8,
  [], "xp:60")

# ====================================================================== CREATE: NUCLEAR
C("Nuclear", "Tecnologia", "Create: Nuclear", "createnuclear:reactor_core")
Q("nu_uranio", 0, 0, "Uranium", "createnuclear:raw_uranium", "createnuclear:raw_uranium*8", "eng_precisao", [], "xp:10", tamanho=1.8, forma="hexagon")
Q("nu_po", 2, 0, "Uranium Powder", "createnuclear:uranium_powder", "createnuclear:uranium_powder*4", "nu_uranio", [], "xp:8")
Q("nu_yellowcake", 4, 0, "Yellowcake", "createnuclear:yellowcake", "createnuclear:yellowcake*2", "nu_po", [], "xp:10")
Q("nu_enriquecido", 6, 0, "Enriching Fire", "createnuclear:enriching_campfire",
  "createnuclear:enriching_campfire createnuclear:enriched_yellowcake*5", "nu_yellowcake", [], "xp:15")
Q("nu_barra", 8, 0, "Fuel Rod", "createnuclear:uranium_rod", "createnuclear:uranium_rod", "nu_enriquecido lat_fabricador", [], "xp:15")
Q("nu_torio", 10, 0, "Thorium", "createnuclear:thorium_rod", "createnuclear:thorium_ingot*5 createnuclear:thorium_rod", "nu_barra", [], "xp:10", opcional=True)

Q("nu_chumbo", 0, -1.5, "Lead", "createnuclear:lead_ingot", "createnuclear:lead_ingot*16", "eng_precisao", [], "xp:10")
Q("nu_vidro", 2, -1.5, "Reinforced Glass", "createnuclear:reinforced_glass", "createnuclear:reinforced_glass*8", "nu_chumbo", [], "xp:8")
Q("nu_traje", 4, -1.5, "Anti-Radiation Suit", "createnuclear:default_anti_radiation_helmet",
  "createnuclear:default_anti_radiation_helmet createnuclear:default_anti_radiation_chestplate "
  "createnuclear:default_anti_radiation_leggings createnuclear:default_anti_radiation_boots", "nu_vidro", [], "xp:20")

Q("nu_aco", 0, 3, "Steel", "createnuclear:steel_ingot", "createnuclear:steel_ingot*16", "eng_precisao", [], "xp:10")
Q("nu_grafite", 2, 4.5, "Graphite Rods", "createnuclear:graphite_rod", "createnuclear:graphite_rod*2", "nu_aco lat_fabricador", [], "xp:10")
Q("nu_casco", 2, 3, "Reactor Casing", "createnuclear:reactor_casing", "createnuclear:reactor_casing*32", "nu_aco lat_carcaca", [], "xp:15")
Q("nu_nucleo", 4, 3, "Reactor Core", "createnuclear:reactor_core", "createnuclear:reactor_core", "nu_casco nu_po", [], "xp:20")
Q("nu_estrutura", 6, 3, "Reactor Frame", "createnuclear:reactor_frame", "createnuclear:reactor_frame", "nu_casco nu_vidro", [], "xp:15")
Q("nu_resfriador", 8, 3, "Reactor Cooler", "createnuclear:reactor_cooler", "createnuclear:reactor_cooler", "nu_casco nu_vidro", [], "xp:15")
Q("nu_planta", 6, 4.5, "Reactor Blueprint", "createnuclear:reactor_blueprint_item", "createnuclear:reactor_blueprint_item", "nu_casco", [], "xp:10")
Q("nu_controle", 10, 3, "Reactor Controller", "createnuclear:reactor_controller", "createnuclear:reactor_controller", "nu_nucleo nu_planta", [], "xp:25")
Q("nu_conexoes", 12, 3, "Reactor Connections", "createnuclear:reactor_output",
  "createnuclear:reactor_rod_input createnuclear:reactor_fluid_input createnuclear:reactor_output", "nu_casco", [], "xp:15")
Q("nu_alarme", 12, 4.5, "Reactor Alarm", "createnuclear:reactor_alarm", "createnuclear:reactor_alarm", "nu_conexoes", [], "xp:10", opcional=True)
Q("nu_reator", 14, 3, "Reactor Online", "createnuclear:reactor_core", "check",
  "nu_nucleo nu_estrutura nu_resfriador nu_controle nu_conexoes nu_barra nu_traje", [], "xp:60", tamanho=1.8, forma="hexagon")

# ====================================================================== CREATE: DEEP SEAS
C("Abismo", "Mundo", "Create: Deep Seas", "create_submarine:ballast_tank")
Q("ab_guia", 0, 0, "Beneath the Surface", "create_submarine:ballast_tank", "check", "eng_voo", [], "xp:10", tamanho=1.8, forma="hexagon")
Q("ab_mergulho", 2, -1.5, "Copper Diving Suit", "create_submarine:diving_chestplate",
  "create:copper_diving_helmet create_submarine:diving_chestplate create_submarine:diving_leggings create:copper_diving_boots",
  "ab_guia", [], "xp:15")
Q("ab_ar", 4, -1.5, "Air Supply", "create_submarine:electrolyzer", "create_submarine:electrolyzer create_submarine:oxygene_diffuser", "ab_mergulho", [], "xp:15")
Q("ab_descompressao", 6, -1.5, "Airlock", "create_submarine:decompression_chamber", "create_submarine:decompression_chamber", "ab_ar", [], "xp:10", opcional=True)
Q("ab_oculos", 2, 0, "Pressure Goggles", "create_submarine:pressure_goggles", "create_submarine:pressure_goggles", "ab_guia", [], "xp:10")
Q("ab_alarme", 4, 0, "Industrial Alarm", "create_submarine:industrial_alarm", "create_submarine:industrial_alarm create_submarine:barometer", "ab_oculos", [], "xp:10")
Q("ab_vidro", 6, 0, "Pressurized Glass", "create_submarine:iron_pressurizer",
  "create_submarine:copper_pressurizer*4 create_submarine:iron_pressurizer*4", "ab_oculos", [], "xp:12")
Q("ab_lastro", 2, 1.5, "Ballast", "create_submarine:ballast_tank", "create_submarine:ballast_tank create_submarine:ballast_vent", "ab_vidro", [], "xp:12")
Q("ab_helice", 4, 1.5, "Going Forward", "create_submarine:submarine_propeller",
  "create_submarine:submarine_propeller*4 create_submarine:water_thruster", "ab_lastro", [], "xp:12")
Q("ab_computador", 6, 1.5, "Onboard Electronics", "create_submarine:command_sub", "create_submarine:command_sub create_submarine:pump_controller create_submarine:sonar", "ab_helice", [], "xp:15")
Q("ab_vela", 2, 3, "Sailing", "create_high_seas:white_sail",
  "create_high_seas:white_sail*2 create_high_seas:rudder create_high_seas:wind_vane create_high_seas:anchor", "ab_guia", [], "xp:10", opcional=True)
Q("ab_submarino", 8, 0, "First Dive", "create_submarine:ballast_tank", "check", "ab_computador ab_ar ab_vidro", [], "xp:50", tamanho=1.8, forma="hexagon")
