#!/usr/bin/env python3
"""Era gates: rewrites other mods' recipes so that Create, Applied Energistics, Oritech and the rockets need each other.

    python3 tools/eras.py    -> pack/extra-config/paxi/datapacks/balance/data/<mod>/recipe/...

Each recipe is read from the mod's jar and only one ingredient changes, so nothing else drifts. It stops with an error if
a mod changed the recipe: run it again after updating Create, AE2, Oritech, Cosmonautics or any addon named below.
The plan behind it: docs/planos/1.2.0-portoes.md
"""
import io, json, sys, zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pack

OUT = pack.ROOT / "pack/extra-config/paxi/datapacks/balance/data"
TUBE, MECHANISM, UNIT, CORE = "create:electron_tube", "create:precision_mechanism", "oritech:processing_unit", "caminhos:skybound_core"

# recipe: changes. A change is (what is there now, what goes in, where): where = None swaps every slot of that ingredient,
# (row, column) swaps that slot alone. "" as the current ingredient means an empty slot.
SWAPS = {
    # III. Sparks & Steel
    "oritech:motor/motorcraft": [("#c:ingots/nickel", TUBE, None)],
    "oritech:assembler/motor": [("#c:ingots/nickel", TUBE, None)],
    "oritech:crafting/assembler": [("minecraft:crafter", "create:mechanical_crafter", None)],
    "oritech:crafting/assembleralt": [("minecraft:crafter", "create:mechanical_crafter", None)],
    "oritech:crafting/pulverizer": [("#c:ingots/nickel", "create:millstone", None)],
    "oritech:crafting/pulverizeralt": [("#c:ingots/nickel", "create:millstone", None)],
    "oritech:crafting/foundry": [("minecraft:cauldron", "create:basin", None)],
    "oritech:crafting/refinery": [("minecraft:cauldron", "create:fluid_tank", None)],
    "oritech:crafting/pump": [("#c:silicon", "create:mechanical_pump", None)],
    "oritech:crafting/treefeller": [("minecraft:iron_axe", "create:mechanical_saw", None)],
    "ae2:network/blocks/inscribers": [("minecraft:piston", "create:mechanical_press", None), ("#c:ingots/copper", TUBE, None)],
    "ae2:network/blocks/storage_drive": [("ae2:engineering_processor", MECHANISM, (2, 1))],
    "ae2:network/blocks/storage_chest": [("", MECHANISM, (1, 1))],
    "ae2:network/blocks/controller": [("ae2:engineering_processor", MECHANISM, None)],
    # IV. Logic & Light
    "ae2:network/blocks/pattern_providers_interface": [("minecraft:crafting_table", UNIT, (2, 1))],
    "ae2:network/crafting/cpu_crafting_unit": [("ae2:calculation_processor", UNIT, (2, 1))],
    "ae2:network/crafting/molecular_assembler": [("ae2:quartz_glass", UNIT, (2, 1))],
    "createnuclear:mechanical_crafting/reactor_controller": [(TUBE, UNIT, None)],
    "create_new_age:shaped/reactor_fuel_acceptor": [("create:andesite_funnel", UNIT, None)],
    "create_new_age:mechanical_crafting/reinforced_motor": [("create:brass_casing", "oritech:motor", None)],
    "createpropulsion:crafting/ion_thruster": [("create:crafter_slot_cover", UNIT, None)],
    "createaddition:mechanical_crafting/tesla_coil": [(TUBE, UNIT, None)],
    "create_radar:crafting/fire_controller": [(MECHANISM, UNIT, None)],
    # V. Beyond the Sky
    "rocketnautics:mechanical_crafting/rocket_thruster": [("#c:plates/titanium", CORE, None)],
    "rocketnautics:mechanical_crafting/booster_thruster": [("#c:plates/titanium", CORE, None)],
    "rocketnautics:crafting/equipment/jetpack": [(MECHANISM, CORE, None)],
    "planetary_expansion:methane_thruster_mount": [("rocketnautics:thruster_mount", CORE, None)],  # the mount has no recipe at all
    "ae2:network/blocks/quantum_link": [("", CORE, (1, 1))],  # two per bridge (the ring would take sixteen)
}
# alloys by hand: a heated Create mixer or the Oritech foundry makes them
OFF = ["oritech:crafting/alloy/steel", "oritech:crafting/alloy/electrum", "oritech:crafting/alloy/adamant"]


def name(ing):
    return "#" + ing["tag"] if "tag" in ing else ing["item"]


def originals(wanted):
    found = {}

    def walk(jar):
        for entry in jar.namelist():
            if entry.startswith("META-INF/jarjar/") and entry.endswith(".jar"):
                walk(zipfile.ZipFile(io.BytesIO(jar.read(entry))))
            elif entry.startswith("data/") and "/recipe/" in entry and entry.endswith(".json"):
                mod, _, path = entry[5:-5].partition("/recipe/")
                if f"{mod}:{path}" in wanted:
                    found[f"{mod}:{path}"] = json.loads(jar.read(entry))
    for jar in pack.mod_jars():
        with zipfile.ZipFile(jar) as z:
            walk(z)
    missing = set(wanted) - set(found)
    if missing:
        sys.exit(f"recipes gone from the mods: {sorted(missing)}")
    return found


def swap(rid, recipe, now, new, where):
    def fail():
        sys.exit(f"{rid}: {now or 'an empty slot'} is not where it was; check the mod's new recipe")
    if "key" not in recipe:  # a list of ingredients
        slots = [i for i, ing in enumerate(recipe["ingredients"]) if name(ing) == now]
        if not slots: fail()
        for i in slots: recipe["ingredients"][i] = {"item": new}
        return
    keys = [k for k, ing in recipe["key"].items() if name(ing) == now]
    if where is None:
        if len(keys) != 1: fail()
        recipe["key"][keys[0]] = {"item": new}
        return
    row, col = where
    if recipe["pattern"][row][col] not in (keys if now else " "): fail()
    letter = next(c for c in "ZYXWVU" if c not in recipe["key"])
    line = recipe["pattern"][row]
    recipe["pattern"][row] = line[:col] + letter + line[col + 1:]
    recipe["key"][letter] = {"item": new}


def write(rid, data):
    mod, path = rid.split(":")
    target = OUT / mod / "recipe" / f"{path}.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def main():
    recipes = originals([*SWAPS, *OFF])
    for rid, changes in SWAPS.items():
        for change in changes:
            swap(rid, recipes[rid], *change)
        write(rid, recipes[rid])
    for rid in OFF:
        write(rid, {"neoforge:conditions": [{"type": "neoforge:false"}], **recipes[rid]})
    print(f"{len(SWAPS)} recipes changed, {len(OFF)} removed")


if __name__ == "__main__":
    main()
