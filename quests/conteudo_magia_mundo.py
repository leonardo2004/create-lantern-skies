# ====================================================================== INICIO
C("Inicio", "Comeco", "Start Here", "minecraft:compass")

Q("inicio_boas_vindas", 0, 0, "Welcome to Lantern Skies", "minecraft:compass", "check", "",
  [])
Q("inicio_jei", 1, -1, "Looking Up Recipes", "minecraft:knowledge_book", "check", "inicio_boas_vindas",
  [])
Q("inicio_ultimine", 1, 0, "Vein Mining", "minecraft:iron_pickaxe", "check", "inicio_boas_vindas",
  [])
Q("inicio_mapa", 1, 1, "Map and Team", "minecraft:filled_map", "check", "inicio_boas_vindas",
  [])
Q("inicio_morte", 2, 1, "If You Fall", "minecraft:bone", "check", "inicio_mapa",
  [])
Q("inicio_conforto", 2, -1, "Sleeping on the Road", "comforts:sleeping_bag_red", "comforts:sleeping_bag_red", "inicio_jei",
  [])
Q("trofeu_engenheiro", 4, -2, "Trophy: Engineer", "create:precision_mechanism", "check", "eng_precisao fer_manyullyn",
  [], dep_um=True)
Q("trofeu_arcanista", 4, -1, "Trophy: Arcanist", "ars_nouveau:archmage_spell_book", "check", "arc_arquimago arc_grimorio",
  [], dep_um=True)
Q("trofeu_explorador", 4, 0, "Trophy: Explorer", "minecraft:end_stone", "check", "exp_end",
  [])
Q("trofeu_arquiteto", 4, 1, "Trophy: Architect", "create:schematicannon", "check", "arq_canhao",
  [])
Q("inicio_lenda", 6, -0.5, "Legend of the Skies", "aeronautics:propeller_bearing", "check",
  "trofeu_engenheiro trofeu_arcanista trofeu_explorador trofeu_arquiteto",
  [], dep_min=2, tamanho=2.0, forma="hexagon")

# ====================================================================== ARMAZENAMENTO
C("Armazenamento", "Comeco", "Storage", "functionalstorage:oak_1")

Q("arm_mochila", 0, 0, "Backpack", "sophisticatedbackpacks:backpack", "sophisticatedbackpacks:backpack", "",
  [])
Q("arm_mochila_up", 1, 0, "Smart Backpack", "sophisticatedbackpacks:pickup_upgrade", "sophisticatedbackpacks:upgrade_base sophisticatedbackpacks:pickup_upgrade", "arm_mochila",
  [])
Q("inicio_inventario", 0, 2, "A Tidy Home", "toms_storage:storage_terminal", "toms_storage:storage_terminal", "",
  [])
Q("arm_conector", 1, 2, "Chest Network", "toms_storage:inventory_connector", "toms_storage:inventory_connector toms_storage:inventory_cable*8", "inicio_inventario",
  [])
Q("arm_fabricar", 2, 2, "Crafting Terminal", "toms_storage:crafting_terminal", "toms_storage:crafting_terminal", "arm_conector",
  [], "xp:3")
Q("inicio_gavetas", 0, 4, "Drawers", "functionalstorage:oak_1", "functionalstorage:oak_1 functionalstorage:storage_controller", "",
  [])
Q("arm_ligar", 1, 4, "Linking Drawers", "functionalstorage:linking_tool", "functionalstorage:linking_tool", "inicio_gavetas",
  [])
Q("arm_melhorias", 2, 4, "More Capacity", "functionalstorage:copper_upgrade", "functionalstorage:copper_upgrade*2", "inicio_gavetas",
  [])
Q("arm_compactar", 2, 5, "Compacting Drawer", "functionalstorage:compacting_drawer", "functionalstorage:compacting_drawer", "inicio_gavetas",
  [])
Q("arm_organizar", 0, -2, "A Clutter-Free Inventory", "minecraft:chest", "check", "",
  [])

# ====================================================================== FERREIRO
C("Ferreiro", "Tecnologia", "Tinkers' Forge", "modernfoundry:pickaxe")

Q("fer_livro", 0, 0, "Read the Manual", "modernfoundry:materials_and_you", "modernfoundry:materials_and_you", "",
  [])
Q("fer_bancadas", 1, -1, "The Workshop", "modernfoundry:part_builder", "modernfoundry:part_builder modernfoundry:tinker_station", "fer_livro",
  [])
Q("fer_picareta", 2, -1, "Your Own Tool", "modernfoundry:pickaxe", "modernfoundry:pickaxe", "fer_bancadas",
  [])
Q("fer_modificar", 3, -1, "Modifiers", "minecraft:redstone", "check", "fer_picareta",
  [], "xp:4")
Q("fer_grout", 1, 1, "Grout", "modernfoundry:grout", "modernfoundry:grout*8", "fer_livro",
  [])
Q("fer_fundidor", 2, 1, "Liquid Metal", "modernfoundry:seared_melter", "modernfoundry:seared_melter", "fer_grout",
  [])
Q("fer_moldagem", 3, 1, "Casting", "modernfoundry:seared_table", "modernfoundry:seared_table modernfoundry:seared_basin modernfoundry:seared_faucet", "fer_fundidor",
  [])
Q("fer_molde_ouro", 4, 1, "Gold Cast", "modernfoundry:pick_head_cast", "modernfoundry:pick_head_cast", "fer_moldagem",
  [])
Q("fer_fundicao_grande", 4, 2, "The Great Smeltery", "modernfoundry:smeltery_controller", "modernfoundry:smeltery_controller", "fer_moldagem",
  [], "xp:6")
Q("fer_ligas", 5, 2, "First Alloys", "modernfoundry:rose_gold_ingot", "modernfoundry:rose_gold_ingot*4", "fer_fundicao_grande",
  [])
Q("fer_cobalto", 6, 2, "Nether Cobalt", "modernfoundry:cobalt_ingot", "modernfoundry:cobalt_ingot*4", "fer_ligas",
  [])
Q("fer_manyullyn", 7, 2, "Master Smith", "modernfoundry:manyullyn_ingot", "modernfoundry:manyullyn_ingot", "fer_cobalto",
  [])
Q("fer_bigorna", 5, 3, "Large Tools", "modernfoundry:tinkers_anvil", "modernfoundry:tinkers_anvil", "fer_fundicao_grande",
  [], "xp:5")
Q("fer_fundicao", 8, 2, "Nether Foundry", "modernfoundry:foundry_controller", "modernfoundry:foundry_controller", "fer_manyullyn",
  [], "xp:8")
Q("fer_ilhas", 2, 3, "Slime Islands", "minecraft:slime_block", "struct:modernfoundry:sky_slime_island", "fer_livro",
  [], "xp:5")
Q("fer_nivel", 6, 3, "Tools That Learn", "minecraft:experience_bottle", "check", "fer_picareta", [], "xp:5")

# ====================================================================== ARS NOUVEAU
C("Arcanista", "Magia", "Ars Nouveau", "ars_nouveau:novice_spell_book")

Q("arc_inicio", 0, 0, "The Call of Magic", "ars_nouveau:worn_notebook", "check", "",
  [])
Q("ars_caderno", 1, 0, "Worn Notebook", "ars_nouveau:worn_notebook", "ars_nouveau:worn_notebook", "arc_inicio",
  [])
Q("arc_ars", 2, 0, "First Spellbook", "ars_nouveau:novice_spell_book", "ars_nouveau:novice_spell_book", "ars_caderno",
  [])
Q("ars_mesa", 3, -1, "Learning Glyphs", "ars_nouveau:scribes_table", "ars_nouveau:scribes_table", "arc_ars",
  [])
Q("ars_imbuir", 3, 0, "Source Gems", "ars_nouveau:imbuement_chamber", "ars_nouveau:imbuement_chamber ars_nouveau:source_gem*8", "arc_ars",
  [])
Q("ars_jarra", 4, 0, "Storing Source", "ars_nouveau:source_jar", "ars_nouveau:source_jar*2", "ars_imbuir",
  [])
Q("ars_gerar", 5, 0, "Generating Source", "ars_nouveau:agronomic_sourcelink", "ars_nouveau:agronomic_sourcelink", "ars_jarra",
  [])
Q("ars_pedestais", 5, 1, "Essences", "ars_nouveau:arcane_pedestal", "ars_nouveau:arcane_pedestal*3", "ars_imbuir",
  [])
Q("arc_aparato", 6, 0, "Enchanting Apparatus", "ars_nouveau:enchanting_apparatus", "ars_nouveau:enchanting_apparatus", "ars_gerar",
  [], "xp:6")
Q("ars_magebloom", 7, -1, "Magebloom", "ars_nouveau:magebloom_fiber", "ars_nouveau:magebloom_fiber*8", "arc_aparato",
  [])
Q("ars_vestes", 8, -1, "Mage Robes", "ars_nouveau:sorcerer_robes", "ars_nouveau:sorcerer_robes", "ars_magebloom",
  [])
Q("ars_ajudante", 7, 0, "Starbuncle", "ars_nouveau:starbuncle_charm", "ars_nouveau:starbuncle_charm", "arc_aparato",
  [])
Q("ars_wixie", 8, 0, "Crafting Wixie", "ars_nouveau:wixie_charm", "ars_nouveau:wixie_charm", "ars_ajudante",
  [])
Q("ars_drygmy", 8, 1, "Drygmy", "ars_nouveau:drygmy_charm", "ars_nouveau:drygmy_charm", "ars_ajudante",
  [])
Q("ars_torre", 7, 1, "Automatic Magic", "ars_nouveau:basic_spell_turret", "ars_nouveau:basic_spell_turret", "arc_aparato",
  [])
Q("ars_aprendiz", 7, 2, "Mage Spellbook", "ars_nouveau:apprentice_spell_book", "ars_nouveau:apprentice_spell_book", "arc_aparato",
  [], "xp:8")
Q("ars_ritual", 8, 2, "Rituals", "ars_nouveau:ritual_brazier", "ars_nouveau:ritual_brazier", "ars_aprendiz",
  [])
Q("ars_quimera", 9, 2, "The Chimera", "ars_nouveau:wilden_tribute", "ars_nouveau:wilden_tribute", "ars_ritual",
  [], "xp:15")
Q("arc_arquimago", 10, 2, "Archmage", "ars_nouveau:archmage_spell_book", "ars_nouveau:archmage_spell_book", "ars_quimera",
  [])
Q("ars_varinha", 7, -2, "Wand", "ars_nouveau:wand", "ars_nouveau:wand", "arc_aparato",
  [])
Q("ars_estoque", 8, -2, "Storage Lectern", "ars_nouveau:storage_lectern", "ars_nouveau:storage_lectern", "arc_aparato",
  [], "xp:4")

# ====================================================================== IRON'S SPELLS
C("Ferro", "Magia", "Iron's Spells", "irons_spellbooks:gold_spell_book")

Q("irn_essencia", 0, 0, "Arcane Essence", "irons_spellbooks:arcane_essence", "irons_spellbooks:arcane_essence*8", "",
  [])
Q("irn_livro", 1, 0, "Your Spellbook", "irons_spellbooks:copper_spell_book", "irons_spellbooks:copper_spell_book", "irn_essencia",
  [])
Q("arc_ferro", 2, 0, "Inscription Table", "irons_spellbooks:inscription_table", "irons_spellbooks:inscription_table", "irn_livro",
  [])
Q("irn_cajado", 2, -1, "Staff", "irons_spellbooks:graybeard_staff", "irons_spellbooks:graybeard_staff", "irn_livro",
  [])
Q("irn_tinta", 3, 0, "Inks", "irons_spellbooks:common_ink", "irons_spellbooks:common_ink", "arc_ferro",
  [])
Q("irn_caldeirao", 4, 0, "Alchemist Cauldron", "irons_spellbooks:alchemist_cauldron", "irons_spellbooks:alchemist_cauldron", "irn_tinta",
  [])
Q("irn_forja", 4, 1, "Scroll Forge", "irons_spellbooks:scroll_forge", "irons_spellbooks:scroll_forge", "irn_tinta",
  [], "xp:5")
Q("irn_tecido", 3, 2, "Magic Cloth", "irons_spellbooks:magic_cloth", "irons_spellbooks:magic_cloth*4", "irn_essencia",
  [])
Q("arc_bigorna", 5, 1, "Arcane Anvil", "irons_spellbooks:arcane_anvil", "irons_spellbooks:arcane_anvil", "irn_forja",
  [])
Q("irn_ouro", 5, 2, "Apprentice Spellbook", "irons_spellbooks:gold_spell_book", "irons_spellbooks:gold_spell_book", "irn_tecido",
  [])
Q("arc_grimorio", 6, 2, "Grand Grimoire", "irons_spellbooks:diamond_spell_book", "irons_spellbooks:diamond_spell_book", "irn_ouro",
  [])
Q("irn_bussola", 3, -2, "Wayward Compass", "irons_spellbooks:wayward_compass", "irons_spellbooks:wayward_compass", "irn_essencia",
  [])
Q("irn_catacumbas", 4, -2, "The Catacombs", "minecraft:skeleton_skull", "struct:irons_spellbooks:catacombs", "irn_bussola",
  [], "xp:15")

# ====================================================================== EXPLORADOR
C("Explorador", "Mundo", "Explorer", "naturescompass:naturescompass")

Q("exp_bussola", 0, 0, "Into the Unknown", "naturescompass:naturescompass", "naturescompass:naturescompass", "",
  [])
Q("exp_estruturas", 1, -1, "Ruin Hunter", "explorerscompass:explorerscompass", "explorerscompass:explorerscompass", "exp_bussola",
  [])
Q("exp_vila", 1, 0, "Civilization", "minecraft:bell", "struct:#minecraft:village", "exp_bussola",
  [])
Q("exp_waystone", 2, 0, "Travel Network", "waystones:waystone", "waystones:waystone", "exp_vila",
  [])
Q("exp_pergaminho", 3, 0, "Emergency Return", "waystones:warp_scroll", "waystones:warp_scroll*2", "exp_waystone",
  [])
Q("exp_saque", 2, -1, "Loot for Everyone", "minecraft:chest", "check", "exp_estruturas",
  [])
Q("exp_artefato", 3, -1, "Artifacts", "artifacts:everlasting_beef", "check", "exp_saque",
  [], "xp:8")
Q("exp_mina", 1, 1, "Deep Mines", "minecraft:rail", "struct:#minecraft:mineshaft", "exp_bussola",
  [])
Q("exp_masmorra", 2, 1, "Dungeons", "minecraft:mossy_cobblestone", "struct:betterdungeons:zombie_dungeon", "exp_mina",
  [])
Q("exp_monumento", 2, 2, "Under the Waves", "minecraft:prismarine", "struct:betteroceanmonuments:ocean_monument", "exp_mina",
  [], "xp:10")
Q("exp_fortaleza", 3, 1, "Eye of the End", "minecraft:ender_eye", "struct:betterstrongholds:stronghold", "exp_masmorra",
  [], "xp:8")
Q("exp_nether", 1, 3, "Through the Veil", "minecraft:obsidian", "dim:minecraft:the_nether", "exp_bussola",
  [])
Q("exp_fortaleza_nether", 2, 3, "Infernal Fortress", "minecraft:nether_bricks", "struct:betterfortresses:fortress", "exp_nether",
  [], "xp:8")
Q("exp_antiga", 2, 4, "Ancient City", "minecraft:sculk", "struct:minecraft:ancient_city", "exp_nether",
  [], "xp:15", opcional=True)
Q("exp_end", 4, 1, "Beyond the End", "minecraft:end_stone", "dim:minecraft:the_end minecraft:end_stone", "exp_fortaleza",
  [])

# ====================================================================== ARQUITETO
C("Arquiteto", "Construcao", "Architect", "rechiseled:chisel")

Q("arq_cinzel", 0, 0, "Hands On", "rechiseled:chisel", "rechiseled:chisel", "",
  [])
Q("arq_copycat", 1, 0, "Free Shapes", "copycats:copycat_slab", "copycats:copycat_slab*8", "arq_cinzel",
  [])
Q("arq_deco", 1, -1, "Industrial Style", "create:industrial_iron_block", "create:industrial_iron_block*16", "arq_cinzel",
  [])
Q("arq_mobilia", 1, 1, "Living Room", "handcrafted:oak_chair", "handcrafted:oak_chair handcrafted:oak_table", "arq_cinzel",
  [])
Q("arq_macaw", 2, -1, "Doors, Windows and Roofs", "minecraft:oak_door", "check", "arq_cinzel",
  [], "xp:4")
Q("arq_globo", 2, 1, "The World on a Shelf", "supplementaries:globe", "supplementaries:globe", "arq_mobilia",
  [])
Q("arq_cordas", 3, 1, "Ropes and Pulleys", "supplementaries:rope", "supplementaries:rope*8", "arq_mobilia",
  [])
Q("arq_planta", 2, 0, "The Blueprint", "create:schematic_and_quill", "create:schematic_and_quill create:schematic_table", "arq_copycat",
  [])
Q("arq_canhao", 3, 0, "Master Builder", "create:schematicannon", "create:schematicannon", "arq_planta",
  [])
Q("arq_megatocha", 0, 2, "A Torch for the Whole Base", "torchmaster:megatorch", "torchmaster:megatorch", "arq_cinzel", [], "xp:3 minecraft:torch*32")

# ====================================================================== COZINHA
C("Cozinha", "Mundo", "Kitchen and Farm", "farmersdelight:cooking_pot")

Q("coz_faca", 0, 0, "Kitchen Knife", "farmersdelight:flint_knife", "farmersdelight:flint_knife", "",
  [])
Q("coz_palha", 1, 0, "Straw", "farmersdelight:straw", "farmersdelight:straw*8", "coz_faca",
  [])
Q("coz_tabua", 1, 1, "Cutting Board", "farmersdelight:cutting_board", "farmersdelight:cutting_board", "coz_faca",
  [])
Q("arq_cozinha", 2, 1, "Pot on the Fire", "farmersdelight:cooking_pot", "farmersdelight:cooking_pot", "coz_tabua",
  [])
Q("coz_fogao", 3, 1, "Stove", "farmersdelight:stove", "farmersdelight:stove farmersdelight:skillet", "arq_cozinha",
  [])
Q("coz_composto", 2, 0, "Rich Soil", "farmersdelight:organic_compost", "farmersdelight:organic_compost*4", "coz_palha",
  [])
Q("coz_cultivos", 3, 0, "New Crops", "farmersdelight:tomato", "check", "coz_composto",
  [])
Q("coz_automacao", 4, 1, "Industrial Kitchen", "create:mechanical_arm", "check", "coz_fogao",
  [], "xp:6")
