# The five eras: what each one opens and the part that leads to the next. Added in 1.2.0.
# The gates themselves are recipes (tools/eras.py), never quests: nothing here locks another chapter.
# English texts: en/42_Eras.txt.
C("Eras", "Comeco", "The Five Eras", "caminhos:skybound_core")
Q("era_1", 0, 0, "", "create:cogwheel", "check", "inicio_boas_vindas", [], "xp:5", tamanho=1.8, forma="hexagon")
Q("era_valvula", 2, 0, "", "create:electron_tube", "create:electron_tube", "era_1", [], "xp:10", forma="gear")
Q("era_2", 4, 0, "", "create:brass_casing", "check", "era_valvula", [], "xp:5", tamanho=1.8, forma="hexagon")
Q("era_mecanismo", 6, 0, "", "create:precision_mechanism", "create:precision_mechanism", "era_2", [], "xp:15", forma="gear")
Q("era_3", 8, 0, "", "oritech:motor", "check", "era_mecanismo", [], "xp:5", tamanho=1.8, forma="hexagon")
Q("era_processador", 8, 2.5, "", "oritech:processing_unit", "oritech:processing_unit", "era_3", [], "xp:20", forma="gear")
Q("era_4", 6, 2.5, "", "ae2:pattern_provider", "check", "era_processador", [], "xp:5", tamanho=1.8, forma="hexagon")
Q("era_nucleo", 4, 2.5, "", "caminhos:skybound_core", "caminhos:skybound_core", "era_4", [], "xp:30", forma="gear")
Q("era_5", 2, 2.5, "", "rocketnautics:rocket_thruster", "check", "era_nucleo", [], "xp:5", tamanho=1.8, forma="hexagon")
Q("era_fim", 0, 2.5, "", "rocketnautics:space_helmet", "check", "era_5 ml_viagem", [], "xp:50", tamanho=1.8, forma="hexagon")
