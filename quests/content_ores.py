# 1.1.0: ore processing across Create, Oritech and Thaumaturge (every step smelts, every machine multiplies) and the
# Deep Drill nodes of Lantern Skies Core. Texts in en/07_Oritech.txt, en/08_OritechAdvanced.txt and en/12_Thaum.txt.
em("Oritech")
Q("ori_gemas", 8, -1, "Ore into Gems", "oritech:iron_gem", "oritech:iron_gem*3", "ori_centrifuga", [], "xp:10")

em("OritechAvancado")
Q("ora_aglomerados", 4, -3, "Clumps", "oritech:iron_clump", "oritech:iron_clump*4", "ora_forja_frag", [], "xp:10")
Q("ora_ponte", 3, -3, "Crushing Wheels First", "create:crushed_raw_iron", "check", "ora_aglomerados", [], "xp:10")
Q("ora_poeira", 5, -3, "Gems into Dust", "oritech:iron_dust", "oritech:iron_dust*8", "ora_atomica ora_aglomerados", [], "xp:12")
Q("ora_refino_minerio", 0, 2, "Ore in the Refinery", "oritech:still_sheol_fire_bucket", "check", "ora_refinaria", [], "xp:10")
Q("ora_nos", 8, -2, "New Nodes", "caminhos:resource_node_zinc", "check", "ora_extrator", [], "xp:12")
Q("ora_no_cobalto", 9, -2, "Cobalt Under the Nether", "caminhos:resource_node_cobalt", "check", "ora_nos", [], "xp:12")

em("Thaum")
Q("th_clusters", 3, 2, "Metal Purification", "thaumaturge:cluster_iron", "thaumaturge:cluster_iron*4", "th_cadinho", [], "xp:12")
