# ====================================================================== THAUMATURGE: PRIMEIROS SEGREDOS
C("Thaum", "Magia", "Thaumaturge: Secrets", "thaumaturge:thaumonomicon")

Q("th_cristais", 0, 0, "Vis Crystals", "thaumaturge:crystal_aer", "check", "",
  [])
Q("th_po", 1, 0, "Salis Mundus", "thaumaturge:salis_mundus", "thaumaturge:salis_mundus*4", "th_cristais",
  [])
Q("th_livro", 2, 0, "Thaumonomicon", "thaumaturge:thaumonomicon", "thaumaturge:thaumonomicon", "th_po",
  [], "xp:8")
Q("th_bancada", 3, -1, "Arcane Workbench", "thaumaturge:arcane_workbench", "thaumaturge:arcane_workbench", "th_livro",
  [])
Q("th_lupa", 4, -1, "Thaumometer", "thaumaturge:thaumometer", "thaumaturge:thaumometer", "th_bancada",
  [], "xp:8")
Q("th_pesquisa", 5, -1, "Research Table", "thaumaturge:research_table", "thaumaturge:scribing_tools thaumaturge:table_wood", "th_lupa",
  [])
Q("th_cadinho", 3, 1, "Crucible", "thaumaturge:crucible", "thaumaturge:crucible", "th_livro",
  [], "xp:8")
Q("th_nitor", 4, 1, "Nitor", "thaumaturge:nitor_yellow", "thaumaturge:nitor_yellow*2", "th_cadinho",
  [])
Q("th_taumio", 5, 1, "Thaumium", "thaumaturge:ingot_thaumium", "thaumaturge:ingot_thaumium*4", "th_cadinho",
  [], "xp:8")
Q("th_oculos", 4, 2.5, "Goggles of Revealing", "thaumaturge:goggles_revealing", "thaumaturge:goggles_revealing", "",
  [], "xp:8")
Q("th_varinha", 2, -2.5, "Your First Wand", "thaumaturge:wand", "check", "th_livro",
  [], "xp:10")
Q("th_aura", 1, 2.5, "Aura and Flux", "thaumaturge:flux_goo_bucket", "check", "",
  [])
Q("th_distorcao", 2, 2.5, "Warp", "thaumaturge:sanity_soap", "check", "",
  [])

# ====================================================================== THAUMATURGE: ARTES
C("ThaumArtes", "Magia", "Thaumaturge: Arts", "thaumaturge:infusion_matrix")

# alquimia
Q("th_fundidor", 0, 0, "Essentia Smeltery", "thaumaturge:smelter_basic", "thaumaturge:smelter_basic thaumaturge:alembic", "",
  [])
Q("th_jarras", 1, 0, "Warded Jars", "thaumaturge:jar_normal", "thaumaturge:jar_normal*4", "",
  [])
Q("th_tubos", 2, 0, "Essentia Tubes", "thaumaturge:tube", "thaumaturge:tube*8", "th_jarras",
  [])
Q("th_catalise", 3, 0, "Thaumatorium", "thaumaturge:thaumatorium", "check", "th_fundidor",
  [], "xp:10")
# artificio
Q("th_bau", 0, 2, "Hungry Chest", "thaumaturge:hungry_chest", "thaumaturge:hungry_chest", "",
  [])
Q("th_broca", 1, 2, "Arcane Bore", "thaumaturge:arcane_bore", "thaumaturge:arcane_bore", "",
  [], "xp:8")
Q("th_espelho", 2, 2, "Magic Mirror", "thaumaturge:mirror", "thaumaturge:mirror*2", "",
  [], "xp:8")
Q("th_ferramenta", 3, 2, "Thaumium Gear", "thaumaturge:thaumium_pickaxe", "thaumaturge:thaumium_pickaxe thaumaturge:thaumium_sword", "",
  [])
# infusao
Q("th_matriz", 0, 4, "Runic Matrix", "thaumaturge:infusion_matrix", "thaumaturge:infusion_matrix thaumaturge:pedestal_arcane*4", "",
  [], "xp:15")
Q("th_botas", 1, 4, "Boots of the Traveller", "thaumaturge:traveller_boots", "thaumaturge:traveller_boots", "th_matriz",
  [], "xp:8", opcional=True)
Q("th_elemental", 2, 4, "Elemental Tool", "thaumaturge:elemental_pickaxe", "thaumaturge:elemental_pickaxe", "th_matriz",
  [], "xp:10", opcional=True)
Q("th_arreio", 3, 4, "Thaumostatic Harness", "thaumaturge:thaumostatic_harness", "thaumaturge:thaumostatic_harness", "th_matriz",
  [], "xp:15", opcional=True)
# auromancia
Q("th_focos", 0, 6, "Focal Manipulator", "thaumaturge:focal_manipulator", "thaumaturge:focal_manipulator thaumaturge:focus_1", "",
  [], "xp:10")
Q("th_recarga", 1, 6, "Recharge Pedestal", "thaumaturge:recharge_pedestal", "thaumaturge:recharge_pedestal", "",
  [])
Q("th_bateria", 2, 6, "Vis Battery", "thaumaturge:vis_battery", "thaumaturge:vis_battery", "",
  [])
# golens
Q("th_golem", 0, 8, "Golemancer's Bell", "thaumaturge:golem_bell", "thaumaturge:golem_bell", "",
  [])
Q("th_selos", 1, 8, "Work Seals", "thaumaturge:seal_blank", "thaumaturge:seal_blank*4", "",
  [])
# perigos e alem
Q("th_limpeza", 0, 10, "Flux Cleanup", "thaumaturge:flux_scrubber", "thaumaturge:flux_scrubber", "",
  [], "xp:10")
Q("th_vazio", 1, 10, "Void Metal", "thaumaturge:ingot_void", "thaumaturge:ingot_void*4", "",
  [], "xp:15", opcional=True)
Q("th_alem", 2, 10, "The Outer Lands", "thaumaturge:eldritch_eye", "dim:thaumaturge:outer_lands", "",
  [], "xp:30", opcional=True, forma="gear")
maestria("mestre_thaum", "ThaumArtes", 5, 5, "Taumaturgo", "thaumaturge:thaumonomicon",
  "th_catalise th_broca th_espelho th_elemental th_arreio th_focos th_bateria th_golem th_limpeza th_alem", 4,
  [""], "xp:30")

# ====================================================================== LANTERNAS: MUNDOS DAS TROPAS
C("MundosLuz", "Lanternas", "Lanterns: Corps Worlds", "createlanterns:oa_flower")

MUNDOS = [
 ("oa", "Oa", "Verde", ""),
 ("korugar", "Korugar", "Amarela", ""),
 ("ysmault", "Ysmault", "Vermelha", ""),
 ("odym", "Odym", "Azul", ""),
 ("zamaron", "Zamaron", "Violeta", ""),
 ("okaara", "Okaara", "Laranja", ""),
 ("ryut", "Ryut", "Negra", ""),
]
for n, (mundo, nome, cor, texto) in enumerate(MUNDOS):
    Q(f"ml_{mundo}", (n % 4) + 1.5, -1 + 2 * (n // 4), nome, "createlanterns:oa_flower", f"dim:createlanterns:{mundo}", "",
      [f"{texto}""{cor.lower()}.",
       ""], "xp:25", opcional=True)
maestria("mestre_mundos", "MundosLuz", 6.5, 0, "", "createlanterns:power_core",
  "ml_oa ml_korugar ml_ysmault ml_odym ml_zamaron ml_okaara ml_ryut", 3, [""], "xp:40")
