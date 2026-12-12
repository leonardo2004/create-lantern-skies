# Crossroads: bridges between mods. Added in Lantern Skies 1.0.
# Every bridge depends only on quests that already existed, so a world that finished them sees the bridge
# unlocked right away. Existing quests get no new requirements. English texts: en/25_Encruzilhada.txt.
# Each prerequisite appears only once as a link in this chapter, otherwise FTB Quests crosses the lines.

C("Encruzilhada", "Comeco", "Crossroads", "waystones:warp_stone")

Q("enc_hub", 0, 0, "Where Paths Meet", "waystones:warp_stone", "check", "inicio_boas_vindas", [], "xp:5", tamanho=2.2, forma="hexagon")

# left column: engines meet magic, metal and machines
ESQ, DIR = -4.1, 4.1
LINHAS = [2.0, 3.7, 5.4, 7.1, 8.8, 10.5, 12.2]
PONTES = [
    # qid, column, row, icon, tasks, dependencies (old quests, plus at most one bridge next to it)
    ("enc_taumico", ESQ, 0, "create_thaumaturgy:thaumic_mechanism", "create_thaumaturgy:thaumic_mechanism", "eng_precisao th_taumio"),
    ("enc_montador", ESQ, 1, "create_thaumaturgy:arcane_assembler", "create_thaumaturgy:arcane_assembler", "enc_taumico lat_braco th_bancada"),
    ("enc_sapo", ESQ, 2, "create_thaumaturgy:mirror_frogport", "create_thaumaturgy:mirror_frogport", "log_p_correntes th_espelho"),
    ("enc_latao_forja", ESQ, 3, "modernfoundry:smeltery_controller", "check", "eng_latao fer_fundicao_grande"),
    ("enc_trituradores", ESQ, 4, "create:crushing_wheel", "modernfoundry:raw_cobalt*8", "lat_rodas fer_cobalto"),
    ("enc_corrente", ESQ, 5, "createaddition:alternator", "check", "eng_energia ori_gerador"),
    ("enc_titanio", ESQ, 6, "rocketnautics:raw_titanium", "rocketnautics:raw_titanium*8", "ori_triturador ml_titanio"),
    # right column: light, sky and the world
    ("enc_luar", DIR, 0, "createlanterns:green_liquid_light_bucket", "check", "eng_prensa cs_amostras lan_lanterna"),
    ("enc_nucleo", DIR, 1, "createlanterns:power_core", "check", "lan_nucleo lat_chama"),
    ("enc_orbita", DIR, 2, "rocketnautics:space_helmet", "check", "eng_voo ml_propulsor ml_capacete"),
    ("enc_porto", DIR, 3, "waystones:waystone", "check", "aer_leme exp_waystone"),
    ("enc_combustivel", DIR, 4, "createdieselgenerators:diesel_engine", "check", "ind_diesel eng_helice"),
    ("enc_aspectos", DIR, 5, "thaumaturge:thaumometer", "check", "th_lupa ori_niquel"),
    ("enc_masmorra", DIR, 6, "naturescompass:naturescompass", "check", "lan_anel exp_masmorra"),
]
for qid, col, linha, icone, tarefas, deps in PONTES:
    Q(qid, col, LINHAS[linha], "", icone, tarefas, deps, [], "xp:10", tamanho=1.4)

# bridges that already existed in other chapters; shown here as links and counted by the final goal
PONTES_ANTIGAS = ["log_i_roda", "log_i_painel", "log_i_pocoes", "arc_tecnomagia", "coz_automacao"]
Q("enc_nove", 0, LINHAS[6], "Nine Bridges, Nine Lights", "createlanterns:power_core", "check",
  " ".join([p[0] for p in PONTES] + PONTES_ANTIGAS), [],
  "xp:30 escolha:create:precision_mechanism*4|oritech:processing_unit*4|thaumaturge:salis_mundus*8|createlanterns:power_core*1",
  dep_min=9, tamanho=2.6, forma="gear")

# links shown inside this chapter: (quest id, column, row). Prerequisites sit beside their bridge.
LINKS_ENCRUZILHADA = []
for qid, col, linha, _, _, deps in PONTES:
    antigas = [d for d in deps.split() if not d.startswith("enc_")]
    y = LINHAS[linha]
    lados = {1: [(-1.9, 0)], 2: [(-1.9, 0), (1.9, 0)], 3: [(-1.9, -0.45), (1.9, 0), (-1.9, 0.45)]}
    if qid == "enc_montador":  # the bridge above already feeds it
        lados = {2: [(-1.9, 0), (1.9, 0)]}
    for d, (dx, dy) in zip(antigas, lados[len(antigas)]):
        LINKS_ENCRUZILHADA.append((d, col + dx, y + dy))
for n, qid in enumerate(PONTES_ANTIGAS):
    LINKS_ENCRUZILHADA.append((qid, 0, 2.8 + n * 1.6))
