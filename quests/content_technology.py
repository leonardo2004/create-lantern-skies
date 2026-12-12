# Q(id, column, row, title, icon, tasks, depends_on, [lines], reward="")  (title and lines are unused: the text is in quests/en)
# tasks: "mod:item*qty"  "check"  "dim:..."  "struct:..."  "adv:..."

# ====================================================================== CREATE: FUNDAMENTOS
C("Engenheiro", "Tecnologia", "Create: Basics", "create:cogwheel")

Q("eng_andesito", 0, 0, "First Cogs", "create:andesite_alloy", "create:andesite_alloy*8", "",
  [])
Q("eng_eixos", 1, 0, "Shafts and Cogs", "create:shaft", "create:shaft*8 create:cogwheel*4 create:large_cogwheel*2", "eng_andesito",
  [])
Q("eng_roda", 2, 0, "Water Power", "create:water_wheel", "create:water_wheel", "eng_eixos",
  [])
Q("eng_vento", 2, 1, "Windmill", "create:windmill_bearing", "create:windmill_bearing create:white_sail*8", "eng_roda",
  [])
Q("eng_oculos", 2, -1, "Seeing the Invisible", "create:goggles", "create:goggles create:wrench", "eng_roda",
  [])
Q("eng_carcaca", 3, 0, "The Andesite Age", "create:andesite_casing", "create:andesite_casing*4", "eng_roda",
  [])
Q("eng_prensa", 4, 0, "Production Line", "create:mechanical_press", "create:mechanical_press create:mechanical_mixer", "eng_carcaca",
  [])
Q("eng_moinho", 3, 1, "Grinding Multiplies", "create:millstone", "create:millstone", "eng_carcaca",
  [])
Q("eng_esteira", 5, 1, "Belts and Funnels", "create:belt_connector", "create:belt_connector create:depot create:andesite_funnel*2", "eng_prensa",
  [])
Q("eng_ventilador", 5, -1, "Processing with Wind", "create:encased_fan", "create:encased_fan", "eng_prensa",
  [])
Q("eng_serra", 6, -1, "Saw and Drill", "create:mechanical_saw", "create:mechanical_saw create:mechanical_drill", "eng_prensa",
  [])
Q("eng_movimento", 7, -1, "Machines that Move", "create:mechanical_bearing", "create:mechanical_bearing create:super_glue", "eng_serra",
  [])
Q("eng_aplicador", 6, 1, "Mechanical Hand", "create:deployer", "create:deployer", "eng_esteira",
  [], "xp:3")

# ====================================================================== CREATE: LATAO, LOGISTICA E TRENS
C("Latao", "Tecnologia", "Create: Brass and Trains", "create:brass_casing")

Q("lat_chama", 0, 0, "Catching a Flame", "create:empty_blaze_burner", "create:empty_blaze_burner create:blaze_burner", "",
  [])
Q("eng_latao", 1, 0, "The Brass Age", "create:brass_ingot", "create:brass_ingot*8", "lat_chama",
  [])
Q("lat_carcaca", 2, 0, "Brass Casing", "create:brass_casing", "create:brass_casing*4", "eng_latao",
  [])
Q("lat_quartzo", 2, 1, "Rose Quartz", "create:polished_rose_quartz", "create:polished_rose_quartz*2 create:electron_tube*2", "eng_latao",
  [])
Q("eng_precisao", 3, 0, "Master Engineer", "create:precision_mechanism", "create:precision_mechanism", "lat_carcaca lat_quartzo",
  [])
Q("lat_braco", 4, -1, "Mechanical Arm", "create:mechanical_arm", "create:mechanical_arm", "eng_precisao",
  [])
Q("lat_velocidade", 4, 0, "Exact Speed", "create:rotation_speed_controller", "create:rotation_speed_controller", "eng_precisao",
  [])
Q("lat_fabricador", 4, 1, "Automatic Crafting", "create:mechanical_crafter", "create:mechanical_crafter*9", "eng_precisao",
  [])
Q("lat_rodas", 5, 1, "Crushing Wheels", "create:crushing_wheel", "create:crushing_wheel*2", "lat_fabricador",
  [], "xp:5")
Q("lat_cobre", 1, 2, "The Copper Age", "create:fluid_tank", "create:fluid_pipe*4 create:mechanical_pump create:fluid_tank*2", "lat_chama",
  [])
Q("lat_bica", 2, 2, "Filling and Draining", "create:spout", "create:spout create:item_drain", "lat_cobre",
  [])
Q("lat_vapor", 3, 2, "Steam Power", "create:steam_engine", "create:steam_engine create:fluid_tank*8", "lat_cobre",
  [], "xp:5")
Q("lat_obsidiana", 5, -1, "Sturdy Sheet", "create:sturdy_sheet", "create:sturdy_sheet*2", "eng_precisao",
  [])
Q("lat_trilhos", 6, -1, "On the Rails", "create:track", "create:track*32 create:railway_casing", "lat_obsidiana",
  [])
Q("lat_trem", 7, -1, "All Aboard!", "create:track_station", "create:track_station", "lat_trilhos",
  [], "xp:8")
Q("lat_pacotes", 3, -2, "Package Logistics", "create:packager", "create:packager create:stock_link", "lat_carcaca",
  [])
Q("lat_pedidos", 4, -2, "Automatic Orders", "create:stock_ticker", "create:stock_ticker create:package_frogport", "lat_pacotes",
  [], "xp:5")

# ====================================================================== CREATE: ENERGIA E INDUSTRIA
C("Industria", "Tecnologia", "Create: Power and Industry", "createaddition:alternator")

Q("ind_fios", 0, 0, "Wires and Coils", "createaddition:rolling_mill", "createaddition:rolling_mill createaddition:copper_spool", "",
  [])
Q("eng_energia", 1, 0, "Spark", "createaddition:alternator", "createaddition:alternator", "ind_fios",
  [])
Q("ind_conectores", 2, 0, "Power Grid", "createaddition:connector", "createaddition:connector*4", "eng_energia",
  [])
Q("ind_motor", 3, -1, "Back to Rotation", "createaddition:electric_motor", "createaddition:electric_motor", "ind_conectores",
  [])
Q("ind_bateria", 3, 1, "Storing Energy", "createaddition:modular_accumulator", "createaddition:modular_accumulator*2", "ind_conectores",
  [], "xp:4")
Q("ind_veio", 0, 3, "Finding the Vein", "createoreexcavation:vein_finder", "createoreexcavation:vein_finder", "",
  [])
Q("ind_sonda", 1, 3, "Drilling Machine", "createoreexcavation:drilling_machine", "createoreexcavation:drilling_machine createoreexcavation:drill", "ind_veio",
  [], "xp:5")
Q("ind_petroleo", 0, 5, "Black Gold", "createdieselgenerators:oil_scanner", "createdieselgenerators:oil_scanner", "",
  [])
Q("ind_bomba", 1, 5, "Pumpjack", "createdieselgenerators:pumpjack_bearing", "createdieselgenerators:pumpjack_bearing*2 createdieselgenerators:pumpjack_hole", "ind_petroleo",
  [])
Q("ind_destilar", 2, 5, "Distillation Tower", "createdieselgenerators:distillation_controller", "createdieselgenerators:distillation_controller", "ind_bomba",
  [])
Q("ind_diesel", 3, 5, "Diesel Engine", "createdieselgenerators:diesel_engine", "createdieselgenerators:diesel_engine", "ind_destilar",
  [], "xp:6")
Q("ind_xp", 0, 7, "Liquid Experience", "create_enchantment_industry:mechanical_grindstone", "create_enchantment_industry:mechanical_grindstone", "",
  [])
Q("arc_tecnomagia", 1, 7, "Technomagic", "create_enchantment_industry:blaze_enchanter", "create_enchantment_industry:blaze_enchanter", "",
  [])
Q("ind_impressora", 2, 7, "Printer", "create_enchantment_industry:printer", "create_enchantment_industry:printer", "arc_tecnomagia",
  [])
Q("ind_forja", 3, 7, "Blaze Forge", "create_enchantment_industry:blaze_forger", "create_enchantment_industry:blaze_forger", "arc_tecnomagia",
  [], "xp:6")

# ====================================================================== AERONAUTICA
C("Aeronautica", "Tecnologia", "Aeronautics and Vehicles", "aeronautics:propeller_bearing")

Q("eng_voo", 0, 0, "Takeoff", "simulated:physics_assembler", "simulated:physics_assembler", "",
  [])
Q("aer_cola", 1, -1, "Honey Glue", "simulated:honey_glue", "simulated:honey_glue", "eng_voo",
  [])
Q("aer_diagrama", 1, 1, "Weight and Balance", "simulated:contraption_diagram", "simulated:contraption_diagram", "eng_voo",
  [])
Q("aer_balao", 2, -2, "Hot Air", "aeronautics:white_envelope", "aeronautics:white_envelope*32 aeronautics:adjustable_burner", "eng_voo",
  [], "xp:4")
Q("aer_vapor", 3, -2, "Steam Balloon", "aeronautics:steam_vent", "aeronautics:steam_vent", "aer_balao",
  [])
Q("aer_altitude", 4, -2, "Altitude", "simulated:altitude_sensor", "simulated:altitude_sensor", "aer_balao",
  [])
Q("eng_helice", 2, 0, "Wings", "aeronautics:propeller_bearing", "aeronautics:propeller_bearing", "eng_voo",
  [])
Q("aer_motor", 3, 0, "Power on Board", "create:blaze_burner", "check", "eng_helice",
  [], "xp:3")
Q("aer_velas", 4, 0, "Lift", "simulated:white_symmetric_sail", "simulated:white_symmetric_sail*8", "eng_helice",
  [])
Q("aer_leme", 4, 1, "At the Helm", "simulated:steering_wheel", "simulated:steering_wheel simulated:throttle_lever", "eng_helice",
  [])
Q("aer_articulacao", 5, 1, "Moving Parts", "simulated:swivel_bearing", "simulated:swivel_bearing", "aer_leme",
  [])
Q("aer_giro", 3, 2, "Gyroscope", "simulated:gyroscopic_mechanism", "simulated:gyroscopic_mechanism", "eng_helice",
  [])
Q("aer_helicoptero", 4, 2, "Helicopter", "aeronautics:gyroscopic_propeller_bearing", "aeronautics:gyroscopic_propeller_bearing", "aer_giro",
  [], "xp:6")
Q("aer_navegacao", 5, 2, "Flying by Instruments", "simulated:navigation_table", "simulated:navigation_table simulated:gimbal_sensor", "aer_giro",
  [])
Q("aer_porto", 5, -1, "Sky Dock", "simulated:docking_connector", "simulated:docking_connector*2", "eng_helice",
  [])
Q("aer_levitita", 6, -2, "Levitite", "aeronautics:end_stone_powder", "aeronautics:end_stone_powder*16", "aer_balao",
  [], "xp:10")
Q("eng_rodas", 1, 3, "Hit the Road", "offroad:wheel_mount", "offroad:wheel_mount", "eng_voo",
  [])
Q("aer_tunel", 2, 3, "Tunnel Borer", "offroad:borehead_bearing", "offroad:borehead_bearing offroad:rockcutting_wheel*2", "eng_rodas",
  [], "xp:5")

# ====================================================================== ORITECH: FABRICA
C("Oritech", "Tecnologia", "Oritech: The Factory", "oritech:assembler_block")

Q("ori_niquel", 0, 0, "Nickel", "oritech:nickel_ingot", "oritech:nickel_ingot*16", "",
  [])
Q("ori_aco", 1, 0, "Steel and Coils", "oritech:magnetic_coil", "oritech:steel_ingot*8 oritech:magnetic_coil*4", "ori_niquel",
  [])
Q("ori_gerador", 2, 0, "First Current", "oritech:basic_generator_block", "oritech:basic_generator_block", "ori_aco",
  [])
Q("ori_cabos", 2, 1, "Cables and Wrench", "oritech:energy_pipe", "oritech:energy_pipe*8 oritech:wrench", "ori_gerador",
  [])
Q("ori_motor", 3, 0, "Motors", "oritech:motor", "oritech:motor*4", "ori_gerador",
  [])
Q("ori_triturador", 4, 0, "Doubling Ores", "oritech:pulverizer_block", "oritech:pulverizer_block", "ori_motor",
  [])
Q("ori_fornalha", 4, -1, "Powered Furnace", "oritech:powered_furnace_block", "oritech:powered_furnace_block", "ori_motor",
  [])
Q("ori_nucleos", 4, 1, "Machine Cores", "oritech:machine_core_2", "oritech:machine_core_1*4 oritech:machine_core_2*4", "ori_motor",
  [])
Q("ori_fundicao", 5, 0, "Alloys at Scale", "oritech:foundry_block", "oritech:foundry_block oritech:electrum_ingot*8", "ori_triturador",
  [])
Q("ori_adamantina", 6, 0, "Adamant", "oritech:adamant_ingot", "oritech:adamant_ingot*4", "ori_fundicao",
  [])
Q("ori_montador", 7, 0, "The Assembler", "oritech:assembler_block", "oritech:assembler_block", "ori_adamantina",
  [], "xp:5")
Q("ori_centrifuga", 8, 0, "Centrifuge", "oritech:centrifuge_block", "oritech:centrifuge_block", "ori_montador",
  [])
Q("ori_carbono", 9, 0, "Carbon Fiber", "oritech:carbon_fibre_strands", "oritech:carbon_fibre_strands*8", "ori_centrifuga",
  [])
Q("ori_plastico", 10, 0, "Plastic", "oritech:plastic_sheet", "oritech:plastic_sheet*8", "ori_carbono",
  [])
Q("ori_processador", 11, 0, "Processing Unit", "oritech:processing_unit", "oritech:processing_unit*4", "ori_plastico",
  [], "xp:6")
Q("ori_addons", 8, 1, "Machine Addons", "oritech:machine_speed_addon", "oritech:machine_speed_addon oritech:machine_efficiency_addon", "ori_nucleos ori_montador",
  [])
Q("ori_bateria", 7, 1, "Basic Battery", "oritech:basic_battery", "oritech:basic_battery*2", "ori_montador",
  [])
Q("ori_logistica", 3, 2, "Item Transport", "oritech:item_pipe", "oritech:item_pipe*16", "ori_cabos",
  [])
Q("ori_biocombustivel", 5, 2, "Green Power", "oritech:bio_generator_block", "oritech:bio_generator_block", "ori_nucleos",
  [])

# ====================================================================== ORITECH: FRONTEIRA
C("OritechAvancado", "Tecnologia", "Oritech: The Frontier", "oritech:laser_arm_block")

Q("ora_lente", 0, 0, "Enderic Lens", "oritech:enderic_lens", "oritech:enderic_lens", "",
  [])
Q("ora_laser", 1, 0, "Enderic Laser", "oritech:laser_arm_block", "oritech:laser_arm_block oritech:target_designator", "ora_lente",
  [], "xp:5")
Q("ora_fluxita", 2, 0, "Fluxite", "oritech:fluxite", "oritech:fluxite*8", "ora_laser",
  [])
Q("ora_fluxgate", 3, 0, "Flux Gate", "oritech:flux_gate", "oritech:flux_gate*2", "ora_fluxita",
  [])
Q("ora_forja_frag", 4, -1, "Fragment Forge", "oritech:fragment_forge_block", "oritech:fragment_forge_block", "ora_fluxgate",
  [], "xp:6")
Q("ora_energita", 4, 0, "Energite", "oritech:energite_ingot", "oritech:energite_ingot*4", "ora_fluxita",
  [])
Q("ora_bat_avancada", 5, 0, "Advanced Battery", "oritech:advanced_battery", "oritech:advanced_battery", "ora_energita",
  [])
Q("ora_ferramentas", 6, -1, "Powered Tools", "oritech:hand_drill", "oritech:hand_drill", "ora_bat_avancada",
  [])
Q("ora_jetpack", 6, 0, "Jetpack", "oritech:jetpack", "oritech:jetpack", "ora_bat_avancada",
  [], "xp:8")
Q("ora_exo", 6, 1, "Exosuit", "oritech:exo_chestplate", "oritech:exo_helmet oritech:exo_chestplate oritech:exo_leggings oritech:exo_boots", "ora_bat_avancada",
  [], "xp:8")
Q("ora_refinaria", 1, 2, "Refinery", "oritech:refinery_block", "oritech:refinery_block", "",
  [])
Q("ora_combustivel", 2, 2, "Fuel Generator", "oritech:fuel_generator_block", "oritech:fuel_generator_block", "ora_refinaria",
  [], "xp:6")
Q("ora_atomica", 5, -2, "Atomic Forge", "oritech:atomic_forge_block", "oritech:atomic_forge_block", "ora_fluxgate",
  [])
Q("ora_duratina", 4, -2, "Duratium", "oritech:duratium_ingot", "oritech:duratium_ingot*4", "ora_fluxgate",
  [])
Q("ora_prometeu", 6, -2, "Prometheum", "oritech:prometheum_ingot", "oritech:prometheum_ingot", "ora_atomica",
  [], "xp:30 minecraft:netherite_ingot")
Q("ora_extrator", 7, -2, "Bedrock Extractor", "oritech:deep_drill_block", "oritech:deep_drill_block", "ora_atomica",
  [], "xp:10")
Q("ora_drones", 7, -1, "Cargo Drones", "oritech:drone_port_block", "oritech:drone_port_block*2", "ora_atomica",
  [], "xp:8")
Q("ora_ciber", 2, 4, "Augmented Body", "oritech:augment_application_block", "oritech:augment_application_block oritech:simple_augment_station", "",
  [], "xp:8")
Q("ora_reator", 4, 4, "Nuclear Reactor", "oritech:reactor_controller", "oritech:reactor_controller oritech:reactor_rod oritech:uranium_pellet", "ora_duratina",
  [], "xp:15")
Q("ora_acelerador", 6, 4, "Particle Accelerator", "oritech:accelerator_controller", "oritech:accelerator_controller oritech:accelerator_motor oritech:accelerator_ring*8", "ora_reator",
  [], "xp:20")
